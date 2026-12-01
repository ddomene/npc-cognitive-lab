"""
Módulo de Bloques de Memoria Central en Contexto (core/core_memory.py).
Inspirado en Letta (MemGPT), Memory Blocks y Virtual Context Management:
- Proporciona bloques estructurados y editables que residen permanentemente en el contexto de inferencia.
- Cada bloque tiene etiqueta, descripción ontológica, límite estricto de caracteres y valor textual.
- Los agentes cuentan con herramientas primitivas para auto-editar sus bloques:
  * core_memory_append(label, content)
  * core_memory_replace(label, old_content, new_content)
  * core_memory_rewrite(label, new_content)
- Mantiene aislados los bloques de <persona>, <human_player>, <active_task> y <scratchpad>.
"""
from dataclasses import dataclass, field, asdict
from typing import Dict, List, Any, Optional

@dataclass
class CoreMemoryBlock:
    """Bloque individual de memoria central en contexto."""
    label: str                    # 'persona', 'human', 'active_task', 'scratchpad', 'social_focus'
    description: str              # Instrucción para el LLM sobre el propósito del bloque
    value: str                    # Contenido textual activo en el prompt
    char_limit: int = 1500        # Presupuesto estricto de caracteres para evitar context bloat
    read_only: bool = False       # Si el bloque es inmutable o auto-editable por el agente

    @property
    def chars_current(self) -> int:
        return len(self.value)

    @property
    def is_full(self) -> bool:
        return self.chars_current >= self.char_limit

    def to_xml(self) -> str:
        return (
            f"<{self.label}>\n"
            f"<description>{self.description}</description>\n"
            f"<metadata chars_current=\"{self.chars_current}\" chars_limit=\"{self.char_limit}\"/>\n"
            f"<value>\n{self.value}\n</value>\n"
            f"</{self.label}>"
        )


class CoreMemoryManager:
    """
    Gestor de bloques de memoria central en contexto al estilo Letta / MemGPT.
    Mantiene el estado consciente siempre visible en el prompt del NPC.
    """
    def __init__(self, agent_name: str, role: str, persona_desc: str, player_name: str = "Aventurero"):
        self.agent_name = agent_name
        self.blocks: Dict[str, CoreMemoryBlock] = {}
        self._initialize_default_blocks(role, persona_desc, player_name)

    def _initialize_default_blocks(self, role: str, persona_desc: str, player_name: str):
        # 1. Bloque de Persona (Identidad, valores, rol y postura)
        self.blocks["persona"] = CoreMemoryBlock(
            label="persona",
            description="Detalles inquebrantables sobre tu identidad, oficio y tono de voz que debes encarnar.",
            value=f"Eres {self.agent_name}, {role} en Aethelgard. {persona_desc.strip()}",
            char_limit=2000,
            read_only=False
        )

        # 2. Bloque del Jugador (Modelo del Interlocutor / Human Profile)
        self.blocks["human"] = CoreMemoryBlock(
            label="human",
            description=f"Información, impresiones y nivel de confianza acumulado sobre el interlocutor ({player_name}).",
            value=f"Nombre: {player_name}. Viajero que recorre el valle. Actitud hasta el momento: prudente.",
            char_limit=1200,
            read_only=False
        )

        # 3. Bloque de Tarea Activa / Objetivo Inmediato
        self.blocks["active_task"] = CoreMemoryBlock(
            label="active_task",
            description="Misión, quehacer artesanal o propósito inmediato que guía tus acciones en este turno.",
            value=f"Atender los quehaceres habituales del oficio de {role}.",
            char_limit=800,
            read_only=False
        )

        # 4. Bloque Scratchpad / Reflexión Dinámica de Trabajo
        self.blocks["scratchpad"] = CoreMemoryBlock(
            label="scratchpad",
            description="Espacio de notas de trabajo en curso, sospechas temporales o cálculos inmediatos.",
            value="(Sin notas inmediatas de trabajo)",
            char_limit=800,
            read_only=False
        )

    def get_block(self, label: str) -> Optional[CoreMemoryBlock]:
        return self.blocks.get(label.lower())

    def append(self, label: str, content: str) -> Dict[str, Any]:
        """Herramienta core_memory_append: añade información al bloque respetando el char_limit."""
        block = self.get_block(label)
        if not block:
            return {"success": False, "error": f"El bloque '{label}' no existe en la memoria central."}
        if block.read_only:
            return {"success": False, "error": f"El bloque '{label}' es de solo lectura."}

        new_val = (block.value.rstrip() + "\n" + content.strip()).strip()
        if len(new_val) > block.char_limit:
            # Poda de seguridad: descartar líneas antiguas si excede el límite
            lines = new_val.split("\n")
            while len("\n".join(lines)) > block.char_limit and len(lines) > 1:
                lines.pop(0)
            new_val = "\n".join(lines)

        block.value = new_val
        return {"success": True, "label": label, "chars_current": block.chars_current, "char_limit": block.char_limit}

    def replace(self, label: str, old_content: str, new_content: str) -> Dict[str, Any]:
        """Herramienta core_memory_replace: sustituye texto exacto dentro del bloque."""
        block = self.get_block(label)
        if not block:
            return {"success": False, "error": f"El bloque '{label}' no existe."}
        if block.read_only:
            return {"success": False, "error": f"El bloque '{label}' es de solo lectura."}
        if old_content not in block.value:
            return {"success": False, "error": f"Texto antiguo no encontrado dentro de '{label}'."}

        block.value = block.value.replace(old_content, new_content, 1)
        return {"success": True, "label": label, "chars_current": block.chars_current}

    def rewrite(self, label: str, new_value: str) -> Dict[str, Any]:
        """Reescribe por completo el contenido de un bloque."""
        block = self.get_block(label)
        if not block:
            return {"success": False, "error": f"El bloque '{label}' no existe."}
        if block.read_only:
            return {"success": False, "error": f"El bloque '{label}' es de solo lectura."}

        block.value = new_value[:block.char_limit].strip()
        return {"success": True, "label": label, "chars_current": block.chars_current}

    def compile_for_prompt(self) -> str:
        """Compila todos los bloques de memoria central en formato estructurado para el system prompt."""
        xml_blocks = [b.to_xml() for b in self.blocks.values()]
        return (
            "<core_memory>\n"
            "<!-- Bloques de Memoria Central Consciente Pinned in Context (Letta / MemGPT Style) -->\n"
            + "\n\n".join(xml_blocks) + "\n"
            "</core_memory>"
        )

    def to_dict(self) -> Dict[str, Any]:
        return {
            label: {
                "label": b.label,
                "description": b.description,
                "value": b.value,
                "chars_current": b.chars_current,
                "char_limit": b.char_limit,
                "read_only": b.read_only
            }
            for label, b in self.blocks.items()
        }
