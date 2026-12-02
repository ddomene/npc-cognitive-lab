"""
Herramientas de Auto-Edición Autónoma de Memoria (memory/memory_tools.py).
Inspirado en Letta / MemGPT (Memory Blocks + Virtual Context Management) y Zep/Graphiti:
Permite que el NPC (ya sea vía operaciones JSON emitidas por el LLM o mediante extracción
cognitiva determinista cuando el LLM local está offline) actualice de forma autónoma:
  - core_memory_append(label, content)
  - core_memory_replace(label, old_content, new_content)
  - core_memory_rewrite(label, new_value)
  - assert_bitemporal_fact(subject, predicate, object_value, confidence)
  - update_entity_relation(target_entity, relation_type, sentiment, weight, notes)
"""
import json
import logging
import re
from typing import Any, Dict, List, Optional, Tuple
from memory.cognitive_cortex import VanguardCognitiveCortex

logger = logging.getLogger(__name__)


MEMORY_OPS_PATTERN = re.compile(r"<memory_ops>\s*(\[[\s\S]*?\])\s*</memory_ops>", re.IGNORECASE)


class MemoryToolExecutor:
    """Valida y ejecuta operaciones estructuradas de auto-edición sobre un VanguardCognitiveCortex."""

    ALLOWED_TOOLS = {
        "core_memory_append",
        "core_memory_replace",
        "core_memory_rewrite",
        "assert_bitemporal_fact",
        "update_entity_relation",
    }

    @classmethod
    def extract_memory_ops_from_text(cls, raw_text: str) -> Tuple[str, List[Dict[str, Any]]]:
        """
        Extrae un bloque opcional <memory_ops>[...]</memory_ops> de la salida del LLM
        y devuelve (texto_limpio_para_el_usuario, lista_de_operaciones).
        """
        if not raw_text:
            return "", []
        match = MEMORY_OPS_PATTERN.search(raw_text)
        if not match:
            return raw_text.strip(), []

        clean_text = MEMORY_OPS_PATTERN.sub("", raw_text).strip()
        try:
            ops = json.loads(match.group(1))
            if isinstance(ops, list):
                valid_ops = [op for op in ops if isinstance(op, dict)]
                return clean_text, valid_ops
        except Exception as exc:
            logger.debug("Bloque <memory_ops> malformado ignorado: %s", exc)
        return clean_text, []

    @classmethod
    def execute_operations(cls, cortex: VanguardCognitiveCortex,
                           operations: List[Dict[str, Any]],
                           current_tick: int = 0) -> List[Dict[str, Any]]:
        """Ejecuta de forma segura una lista de operaciones de auto-edición de memoria."""
        results: List[Dict[str, Any]] = []
        if not cortex or not operations:
            return results

        for op in operations:
            tool = str(op.get("tool") or op.get("op") or "").strip().lower()
            if tool not in cls.ALLOWED_TOOLS:
                results.append({"tool": tool, "success": False, "error": "herramienta_no_permitida"})
                continue

            if tool == "core_memory_append":
                label = str(op.get("label", "human")).strip().lower()
                content = str(op.get("content", "")).strip()
                if content:
                    res = cortex.core_memory.append(label, content)
                    results.append({"tool": tool, **res})

            elif tool == "core_memory_replace":
                label = str(op.get("label", "human")).strip().lower()
                old_c = str(op.get("old_content", "")).strip()
                new_c = str(op.get("new_content", "")).strip()
                if old_c:
                    res = cortex.core_memory.replace(label, old_c, new_c)
                    results.append({"tool": tool, **res})

            elif tool == "core_memory_rewrite":
                label = str(op.get("label", "scratchpad")).strip().lower()
                new_v = str(op.get("new_value", op.get("content", ""))).strip()
                if new_v:
                    res = cortex.core_memory.rewrite(label, new_v)
                    results.append({"tool": tool, **res})

            elif tool == "assert_bitemporal_fact":
                subj = str(op.get("subject", "")).strip()
                pred = str(op.get("predicate", "")).strip()
                obj_v = str(op.get("object_value", op.get("object", ""))).strip()
                conf = float(op.get("confidence", 0.85))
                if subj and pred and obj_v:
                    fact = cortex.bi_temporal.assert_fact(
                        subject=subj,
                        predicate=pred,
                        object_value=obj_v,
                        tick=current_tick,
                        source_type=str(op.get("source_type", "direct_observation")),
                        source_agent=str(op.get("source_agent", "self")),
                        confidence=max(0.1, min(1.0, conf)),
                    )
                    results.append({"tool": tool, "success": True, "fact_id": fact.id})

            elif tool == "update_entity_relation":
                target = str(op.get("target_entity", op.get("target", ""))).strip()
                rel_type = str(op.get("relation_type", "ACQUAINTANCE")).strip().upper()
                sent = float(op.get("sentiment", 0.0))
                weight = float(op.get("weight", 0.75))
                notes = str(op.get("notes", "")).strip()
                if target:
                    cortex.add_entity_relation(
                        source_entity=cortex.agent_name,
                        target_entity=target,
                        relation_type=rel_type,
                        weight=max(0.0, min(1.0, weight)),
                        sentiment=max(-1.0, min(1.0, sent)),
                        tick=current_tick,
                        notes=notes,
                    )
                    results.append({"tool": tool, "success": True, "target": target, "relation_type": rel_type})

        return results

    @classmethod
    def extract_and_apply_from_turn(cls, cortex: VanguardCognitiveCortex,
                                    interlocutor_name: str,
                                    user_message: str,
                                    current_tick: int = 0) -> List[Dict[str, Any]]:
        """
        Extracción determinista de respaldo (0 tokens) cuando el LLM está offline o no emitió
        <memory_ops>. Captura presentaciones, preferencias, promesas y aserciones fácticas
        explícitas del interlocutor y las persiste en CoreMemory + BiTemporal + EntityGraph.
        """
        if not cortex or not user_message:
            return []

        ops: List[Dict[str, Any]] = []
        msg = user_message.strip()

        # 1. Presentación personal ("Me llamo X", "Mi nombre es X")
        m_name = re.search(r"\b(?:[Mm]e\s+llamo|[Mm]i\s+nombre\s+es)\s+([A-ZÁÉÍÓÚÑ][a-záéíóúñ]+(?:\s+[A-ZÁÉÍÓÚÑ][a-záéíóúñ]+)?)", msg)
        if m_name:
            claimed_name = m_name.group(1).strip()
            ops.append({
                "tool": "core_memory_append",
                "label": "human",
                "content": f"- Se presentó como {claimed_name} (Tick {current_tick})."
            })
            ops.append({
                "tool": "assert_bitemporal_fact",
                "subject": interlocutor_name,
                "predicate": "nombre_declarado",
                "object_value": claimed_name,
                "source_type": "social_transmission",
                "source_agent": interlocutor_name,
                "confidence": 0.90,
            })

        # 2. Oficio u origen declarado ("Soy herrero", "Vengo de Bahiagris")
        m_role = re.search(r"\bsoy\s+(?:un|una)?\s*([a-záéíóúñ]{4,24}(?:\s+de\s+[A-Za-záéíóúñ]+)?)", msg, re.IGNORECASE)
        if m_role:
            role_val = m_role.group(1).strip()
            if role_val.lower() not in ("nuevo", "nueva", "viajero", "viajera", "amigo", "amiga"):
                ops.append({
                    "tool": "assert_bitemporal_fact",
                    "subject": interlocutor_name,
                    "predicate": "oficio_declarado",
                    "object_value": role_val,
                    "source_type": "social_transmission",
                    "source_agent": interlocutor_name,
                    "confidence": 0.80,
                })
                ops.append({
                    "tool": "core_memory_append",
                    "label": "human",
                    "content": f"- Afirma ser {role_val}."
                })

        # 3. Preferencias explícitas ("Me gusta X", "Prefiero X", "Odio X")
        m_pref = re.search(r"\b(me gusta|prefiero|odio|detesto)\s+([^.!?;]{3,60})", msg, re.IGNORECASE)
        if m_pref:
            verb = m_pref.group(1).lower()
            obj = m_pref.group(2).strip()
            pred = "prefiere" if verb in ("me gusta", "prefiero") else "rechaza"
            ops.append({
                "tool": "assert_bitemporal_fact",
                "subject": interlocutor_name,
                "predicate": pred,
                "object_value": obj,
                "source_type": "social_transmission",
                "source_agent": interlocutor_name,
                "confidence": 0.85,
            })
            ops.append({
                "tool": "core_memory_append",
                "label": "human",
                "content": f"- {pred.capitalize()}: {obj}."
            })

        # 4. Aserciones de precio/estado del mundo ("El trigo cuesta 14 monedas", "El paso norte está cortado")
        m_price = re.search(r"\b(?:el|la)\s+([a-záéíóúñ\s]{3,25}?)\s+(cuesta|vale|está a)\s+(\d+(?:[\.,]\d+)?\s*(?:monedas(?:\s+de\s+plata)?|mp))", msg, re.IGNORECASE)
        if m_price:
            subj = m_price.group(1).strip().capitalize()
            val = m_price.group(3).strip()
            ops.append({
                "tool": "assert_bitemporal_fact",
                "subject": subj,
                "predicate": "precio_actual",
                "object_value": val,
                "source_type": "social_transmission",
                "source_agent": interlocutor_name,
                "confidence": 0.72,
            })

        # 5. Promesas o compromisos ("Prometo X", "Te traeré X")
        m_prom = re.search(r"\b(?:prometo|te prometo|te traeré|te traere|me comprometo a)\s+([^.!?;]{4,80})", msg, re.IGNORECASE)
        if m_prom:
            promise_txt = m_prom.group(1).strip()
            ops.append({
                "tool": "core_memory_append",
                "label": "scratchpad",
                "content": f"- Promesa de {interlocutor_name} (T-{current_tick}): {promise_txt}."
            })
            ops.append({
                "tool": "update_entity_relation",
                "target_entity": interlocutor_name,
                "relation_type": "PROMISED_TO",
                "sentiment": 0.35,
                "weight": 0.75,
                "notes": f"Prometió: {promise_txt}",
            })

        return cls.execute_operations(cortex, ops, current_tick=current_tick)
