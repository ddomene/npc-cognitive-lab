"""
Módulo de Teoría de la Mente Recursiva (Theory of Mind - ToM — Fase 2) para Aethelgard.
- Modelado de estados mentales de 2º orden: registro explícito de creencias que otros agentes
  mantienen sobre hechos del mundo (`other_beliefs`) y detección de creencias falsas (Sally-Anne).
- Detección dinámica de contradicciones contra CUALQUIER hecho vigente en BiTemporalMemoryStore
  y KnowledgeGraph (polaridad de negación, desacuerdo numérico, antonimia de estado) más soporte
  opcional de verificación NLI vía LLM local. Zero frases hardcodeadas.
"""
from dataclasses import dataclass, field
from typing import Dict, Any, List, Optional, Tuple
import re
import time

from memory.embeddings import normalize_spanish, tokenize_spanish


NEGATION_MARKERS = {"no", "nunca", "jamas", "ningun", "ninguna", "ninguno", "tampoco", "falso", "mentira", "imposible"}

ANTONYM_PAIRS = [
    ("abiert", "cortad"), ("abiert", "cerrad"),
    ("segur", "peligros"), ("paz", "guerra"), ("aliad", "enemig"),
    ("barat", "car"), ("abundant", "escas"), ("honest", "estafador"),
    ("verdader", "fals"), ("legitim", "falsificad"), ("dulce", "amarg"),
    ("calient", "fri"), ("viv", "muert"), ("libre", "encadenad"),
]


@dataclass
class MentalModelOfOther:
    """Modelo mental que el agente mantiene sobre otro habitante o viajero."""
    target_name: str
    inferred_role_intent: str
    perceived_goals: List[str] = field(default_factory=list)
    second_order_beliefs: Dict[str, str] = field(default_factory=dict)
    # Creencias de 1er/2o orden atribuidas al otro sobre hechos del mundo: fact_key -> {value, tick}
    attributed_world_beliefs: Dict[str, Dict[str, Any]] = field(default_factory=dict)
    suspicion_level: float = 0.10
    detected_deceptions: List[Dict[str, Any]] = field(default_factory=list)


class TheoryOfMindEngine:
    """Motor dinámico de estados mentales ajenos, falsas creencias y detección de engaño."""

    def __init__(self, owner_name: str):
        self.owner_name = owner_name
        self.mental_models: Dict[str, MentalModelOfOther] = {}

    def get_or_create_model(self, target_name: str, default_intent: str = "Viajero") -> MentalModelOfOther:
        key = target_name.lower()
        if key not in self.mental_models:
            self.mental_models[key] = MentalModelOfOther(
                target_name=target_name,
                inferred_role_intent=default_intent,
                second_order_beliefs={
                    "imagen_que_tiene_de_mi": "Un habitante ordinario de Aethelgard cumpliendo su oficio"
                }
            )
        return self.mental_models[key]

    def record_other_belief(self, target_name: str, fact_key: str, believed_value: str, tick: int = 0):
        """
        Registra lo que el otro agente presenció o cree sobre un hecho concreto (base de Sally-Anne).
        Si la realidad cambia después mientras target_name no está presente, su creencia queda desfasada.
        """
        model = self.get_or_create_model(target_name)
        model.attributed_world_beliefs[fact_key.lower().strip()] = {
            "believed_value": believed_value.strip(),
            "observed_tick": tick,
        }

    def evaluate_false_belief(self, target_name: str, fact_key: str, actual_current_value: str) -> Dict[str, Any]:
        """
        Evalúa si target_name mantiene una falsa creencia respecto al estado real actual del mundo.
        Devuelve predicción conductual de dónde/cómo actuará target_name basándose en SU creencia.
        """
        model = self.get_or_create_model(target_name)
        rec = model.attributed_world_beliefs.get(fact_key.lower().strip())
        if not rec:
            return {
                "target": target_name,
                "fact_key": fact_key,
                "has_attributed_belief": False,
                "has_false_belief": False,
                "predicted_belief": None,
                "actual_value": actual_current_value,
            }

        believed = rec["believed_value"]
        is_false = normalize_spanish(believed) != normalize_spanish(actual_current_value)
        return {
            "target": target_name,
            "fact_key": fact_key,
            "has_attributed_belief": True,
            "has_false_belief": is_false,
            "predicted_belief": believed,
            "actual_value": actual_current_value,
            "observed_tick": rec["observed_tick"],
            "behavioral_prediction": (
                f"{target_name} actuará asumiendo '{believed}' aunque la realidad actual sea '{actual_current_value}'."
                if is_false
                else f"{target_name} posee información actualizada ('{believed}')."
            ),
        }

    @staticmethod
    def _detect_fact_conflict(stmt_norm: str, fact_subj: str, fact_pred: str, fact_obj: str) -> Tuple[bool, Optional[str]]:
        """
        Compara dinámicamente una afirmación normalizada contra una tripleta (sujeto, predicado, valor).
        Detecta conflictos de polaridad, contradicciones numéricas y pares antónimos sin frases fijas.
        """
        subj_toks = set(tokenize_spanish(fact_subj, stem=True))
        pred_toks = set(tokenize_spanish(fact_pred, stem=True))
        obj_toks = set(tokenize_spanish(fact_obj, stem=True))
        stmt_toks = set(tokenize_spanish(stmt_norm, stem=True))
        stmt_words_raw = set(re.findall(r"[a-z0-9_]+", stmt_norm))
        fact_full_norm = normalize_spanish(f"{fact_subj} {fact_pred} {fact_obj}")
        fact_words_raw = set(re.findall(r"[a-z0-9_]+", fact_full_norm))

        # 1. Debe referirse al mismo sujeto o núcleo temático
        subj_overlap = subj_toks.intersection(stmt_toks)
        if not subj_overlap:
            return False, None

        # Exigir relevancia temática mínima (o predicado u objeto relacionado o sujeto de >=2 tokens coincidente)
        pred_overlap = pred_toks.intersection(stmt_toks)
        obj_overlap = obj_toks.intersection(stmt_toks)
        if not pred_overlap and not obj_overlap and len(subj_overlap) < 1:
            return False, None

        # 2. Conflicto de polaridad de negación sobre el mismo hecho
        stmt_has_neg = bool(stmt_words_raw.intersection(NEGATION_MARKERS))
        fact_has_neg = bool(fact_words_raw.intersection(NEGATION_MARKERS))
        if (pred_overlap or obj_overlap) and (stmt_has_neg != fact_has_neg):
            return True, f"Contradicción de polaridad con el hecho verificado: '{fact_subj} {fact_pred} {fact_obj}'."

        # 3. Conflicto numérico (precios, horas, cantidades) sobre mismo sujeto + predicado/unidad
        fact_nums = re.findall(r"\b\d+(?:[\.,]\d+)?\b", fact_full_norm)
        stmt_nums = re.findall(r"\b\d+(?:[\.,]\d+)?\b", stmt_norm)
        if fact_nums and stmt_nums and (pred_overlap or any(u in stmt_norm for u in ("moneda", "mp", "hora", "minuto", "dia", "precio", "cuesta", "vale"))):
            f_vals = {float(x.replace(",", ".")) for x in fact_nums}
            s_vals = {float(x.replace(",", ".")) for x in stmt_nums}
            if f_vals.isdisjoint(s_vals):
                return True, f"Discrepancia numérica frente al hecho vigente: '{fact_subj} {fact_pred} {fact_obj}'."

        # 4. Conflicto por pares antónimos sobre el mismo sujeto
        for a, b in ANTONYM_PAIRS:
            if (a in fact_full_norm and b in stmt_norm) or (b in fact_full_norm and a in stmt_norm):
                return True, f"Contradicción de estado ('{a}' vs '{b}') frente a: '{fact_subj} {fact_pred} {fact_obj}'."

        return False, None

    def assess_statement_veracity(self, speaker_name: str, statement_text: str,
                                  epistemic_graph=None,
                                  bi_temporal_store=None,
                                  llm_client: Optional[Any] = None) -> Dict[str, Any]:
        """
        Evalúa la veracidad de una afirmación contrastándola dinámicamente contra:
        1. Todos los hechos vigentes de BiTemporalMemoryStore (si se provee).
        2. Todos los nodos del KnowledgeGraph de la CharacterSheet.
        3. Verificación opcional NLI con LLM local si está disponible.
        """
        model = self.get_or_create_model(speaker_name)
        stmt_norm = normalize_spanish(statement_text)

        contradiction_found = False
        reason = None
        matched_fact_id = None

        # 1. Contraste dinámico con BiTemporalMemoryStore
        if bi_temporal_store is not None:
            for fact in bi_temporal_store.query_current_facts():
                conflict, conflict_reason = self._detect_fact_conflict(
                    stmt_norm, fact.subject, fact.predicate, fact.object_value
                )
                if conflict:
                    contradiction_found = True
                    reason = conflict_reason
                    matched_fact_id = fact.id
                    break

        # 2. Contraste dinámico con KnowledgeGraph clásico
        if not contradiction_found and epistemic_graph is not None:
            for node in getattr(epistemic_graph, "nodes", {}).values():
                conflict, conflict_reason = self._detect_fact_conflict(
                    stmt_norm, node.topic, "indica", node.insight
                )
                if conflict:
                    contradiction_found = True
                    reason = conflict_reason
                    matched_fact_id = node.id
                    break

        # 3. Verificación NLI opcional con LLM si sigue sin resolverse y hay hechos relevantes
        if not contradiction_found and llm_client and hasattr(llm_client, "request_structured_json") and bi_temporal_store:
            cur_facts = bi_temporal_store.query_current_facts()[:6]
            if cur_facts:
                facts_str = "\n".join(f"- {f.subject} {f.predicate} {f.object_value}" for f in cur_facts)
                nli_prompt = (
                    f"Hechos verificados que conoce {self.owner_name}:\n{facts_str}\n\n"
                    f"Afirmación de {speaker_name}: \"{statement_text}\"\n"
                    "Responde SOLO JSON: {\"verdict\": \"contradiction\"|\"consistent\"|\"neutral\", \"reason\": \"breve\"}"
                )
                from core.llm_client import call_structured_json
                nli = call_structured_json(llm_client, nli_prompt, max_tokens=120, task_type="tom_nli")
                if isinstance(nli, dict) and nli.get("verdict") == "contradiction":
                    contradiction_found = True
                    reason = str(nli.get("reason") or "Contradicción semántica detectada por NLI.").strip()

        if contradiction_found:
            model.suspicion_level = min(1.0, round(model.suspicion_level + 0.35, 3))
            model.detected_deceptions.append({
                "statement": statement_text,
                "contradiction_basis": reason,
                "matched_fact_id": matched_fact_id,
                "timestamp": time.time(),
            })
            verdict = "deception_detected"
            internal_thought = (
                f"ToM: Detecto contradicción en {speaker_name} ({reason}). "
                f"Sospecha incrementada a {model.suspicion_level:.2f}."
            )
        else:
            verdict = "verifiable" if len(statement_text.strip()) > 15 else "neutral_claim"
            internal_thought = f"ToM: La afirmación de {speaker_name} es consistente con mi conocimiento vigente."

        return {
            "verdict": verdict,
            "suspicion_level": model.suspicion_level,
            "internal_thought": internal_thought,
            "contradiction_reason": reason,
            "matched_fact_id": matched_fact_id,
        }

    def formulate_tactical_deception_or_compliance(self, target_name: str,
                                                   tactical_intent: str) -> Dict[str, str]:
        """Utiliza creencias de segundo orden para adoptar una postura táctica coherente."""
        model = self.get_or_create_model(target_name)
        perceived_by_other = model.second_order_beliefs.get("imagen_que_tiene_de_mi", "Habitante tranquilo")

        if tactical_intent == "disimular_agencia":
            speech = "Solo atiendo mis modestos asuntos en la comarca; no busco problemas ni meto la nariz en cuentas ajenas..."
            stage_dir = "baja la mirada con aparente mansedumbre mientras observa cada detalle del entorno"
            rationale = f"Aprovecha la percepción de {target_name} ('{perceived_by_other}') para mantener la iniciativa en silencio."
        elif tactical_intent == "negociar_con_firmeza":
            speech = "Sé bien qué pretendes y conozco el valor real de lo que hay en juego. Hablemos con claridad y de igual a igual."
            stage_dir = "mantiene contacto visual inquebrantable con postura erguida"
            rationale = "Rompe deliberadamente cualquier expectativa de sumisión que el interlocutor asumía."
        else:
            speech = "Entendido, obraré según dicte la prudencia."
            stage_dir = "asiente con cortesía sobria"
            rationale = "Mantiene la coherencia superficial sin revelar planes."

        return {
            "speech": speech,
            "stage_direction": stage_dir,
            "strategic_rationale": rationale,
        }
