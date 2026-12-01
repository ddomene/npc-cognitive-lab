"""
Biblioteca de Habilidades Procedimentales Ejecutables (memory/skill_library.py).
Inspirado en Voyager (NVIDIA/Caltech), GARP (Godot Engine) y SuperLocalMemory 4.0:
- Permite almacenar recetas, técnicas artesanales y protocolos de trabajo como esquemas de acción ejecutables.
- Desacopla la ejecución de tareas físicas del LLM: una vez aprendida la habilidad, se ejecuta a 0 tokens y 0 ms.
- Valida precondiciones (herramientas, ingredientes, estado de estación), orquesta pasos y produce efectos medibles.
"""
from dataclasses import dataclass, field, asdict
from typing import Dict, List, Any, Optional, Tuple, Callable
import time

@dataclass
class SkillStep:
    """Paso atómico y determinista dentro de una habilidad procedimental."""
    step_number: int
    action: str              # 'trocear', 'remover', 'hervir', 'hornear', 'martillar', 'fundir', 'mezclar', 'emplatar'
    target: str              # Objeto o estación destino (ej. 'tabla_roble', 'caldero_hierro', 'fogon_piedra')
    duration_ticks: int = 5  # Duración simulada del paso
    narrative_detail: str = ""# Acotación física para visualización


@dataclass
class ExecutableSkill:
    """Definición formal de una habilidad procedimental ejecutable."""
    skill_id: str
    name: str
    category: str            # 'cocina', 'forja', 'panaderia', 'herboristeria', 'artesania', 'musica', 'defensa'
    description: str
    source_origin: str       # 'libro_compendio', 'maestro_tutor', 'deduccion_propia', 'experimento'
    
    # Precondiciones requeridas para su ejecución física
    required_tools: List[str] = field(default_factory=list)          # Ej: ['cuchillo_ancho', 'caldero_hierro']
    required_materials: Dict[str, int] = field(default_factory=dict) # Ej: {'carne_ciervo': 1, 'bayas_enebro': 2}
    required_station: str = "cocina"                                 # Estación física o tipo de sala necesaria
    station_state_req: str = "fuego_encendido"                       # Estado ambiental requerido
    energy_cost: float = 10.0                                        # Gasto homeostático del NPC
    
    # Cadena secuencial de pasos (Behavior Tree / Sequence)
    steps: List[SkillStep] = field(default_factory=list)
    
    # Efectos tangibles en el mundo al completarse con éxito
    produced_item: str = ""
    produced_item_name: str = ""
    nutritional_value: float = 0.0
    market_value_freebucks: float = 2.0
    comfort_bonus: float = 0.0
    
    # Estado de aprendizaje y maestría
    mastery_level: float = 0.20 # 0.10 (teórico/recién leído) a 1.0 (maestro consumado)
    times_practiced: int = 0
    is_quarantined: bool = False # SuperLocalMemory 4.0: habilidades en periodo de verificación
    notes: str = ""

    def evaluate_preconditions(self, available_tools: List[str],
                               available_materials: Dict[str, int],
                               current_station: str,
                               is_station_ready: bool = True) -> Tuple[bool, List[str]]:
        """Comprueba de forma determinista si se cumplen todos los requisitos para ejecutar la habilidad."""
        missing = []
        # Comprobar estación
        if self.required_station and self.required_station not in current_station.lower():
            missing.append(f"Estación no apta (requiere: {self.required_station}, actual: {current_station})")
        if self.station_state_req and not is_station_ready:
            missing.append(f"Estado de estación no listo ({self.station_state_req})")

        # Comprobar herramientas
        avail_tools_lower = [t.lower() for t in available_tools]
        for req_t in self.required_tools:
            if not any(req_t.lower() in t for t in avail_tools_lower):
                missing.append(f"Falta herramienta: {req_t}")

        # Comprobar materiales
        for mat, req_qty in self.required_materials.items():
            avail_qty = available_materials.get(mat.lower(), 0)
            if avail_qty < req_qty:
                missing.append(f"Material insuficiente: {mat} (requiere {req_qty}, disponible {avail_qty})")

        can_execute = len(missing) == 0
        return can_execute, missing

    def execute_procedural_task(self, executor_name: str) -> Dict[str, Any]:
        """
        Ejecuta la habilidad procedimental paso a paso.
        Retorna el resultado tangible, el incremento de maestría y las acotaciones para la escena.
        """
        self.times_practiced += 1
        # El nivel de maestría aumenta con la práctica
        gain = 0.05 * (1.0 - self.mastery_level)
        self.mastery_level = min(1.0, round(self.mastery_level + gain, 3))

        step_logs = []
        for st in self.steps:
            step_logs.append({
                "step": st.step_number,
                "action": st.action,
                "target": st.target,
                "narrative": st.narrative_detail or f"{executor_name} realiza {st.action} sobre {st.target}."
            })

        return {
            "success": True,
            "skill_id": self.skill_id,
            "skill_name": self.name,
            "executor": executor_name,
            "produced_item": self.produced_item,
            "produced_item_name": self.produced_item_name or self.name,
            "market_value_freebucks": self.market_value_freebucks,
            "nutritional_value": self.nutritional_value,
            "comfort_bonus": self.comfort_bonus,
            "new_mastery": self.mastery_level,
            "steps_executed": step_logs,
            "narrative_summary": f"{executor_name} completa con éxito '{self.name}' (Maestría: {int(self.mastery_level*100)}%)."
        }


class SkillLibrary:
    """Almacén indexado de habilidades procedimentales de un NPC."""
    def __init__(self, owner_name: str):
        self.owner_name = owner_name
        self.skills: Dict[str, ExecutableSkill] = {}

    def register_skill(self, skill: ExecutableSkill) -> ExecutableSkill:
        """Registra o actualiza una habilidad en la biblioteca del NPC."""
        self.skills[skill.skill_id] = skill
        return skill

    def get_skill(self, skill_id: str) -> Optional[ExecutableSkill]:
        return self.skills.get(skill_id)

    def find_skills_by_category(self, category: str) -> List[ExecutableSkill]:
        cat_low = category.lower()
        return [s for s in self.skills.values() if s.category.lower() == cat_low]

    def find_skill_by_intent(self, intent_text: str) -> Optional[ExecutableSkill]:
        """Localiza la habilidad más afín a una petición mediante concordancia semántico-léxica directa."""
        text_low = intent_text.lower()
        best_skill = None
        best_matches = 0

        for skill in self.skills.values():
            score = 0
            # Coincidencia por nombre completo o partes
            for word in skill.name.lower().split():
                if len(word) > 3 and word in text_low:
                    score += 2
            # Coincidencia por producto generado
            for word in (skill.produced_item_name or skill.produced_item).lower().split():
                if len(word) > 3 and word in text_low:
                    score += 2
            # Coincidencia por ingredientes o descripción
            for mat in skill.required_materials.keys():
                if mat.lower() in text_low:
                    score += 1
            if score > best_matches:
                best_matches = score
                best_skill = skill

        if best_matches >= 2:
            return best_skill
        return None

    def to_diagnostics_list(self) -> List[Dict[str, Any]]:
        """Serializa la biblioteca de habilidades para el panel de telemetría e inspección."""
        return [asdict(s) for s in self.skills.values()]
