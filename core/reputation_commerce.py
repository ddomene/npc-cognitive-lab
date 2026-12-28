"""
Motor de Reputación Comercial, Gratitud a Largo Plazo y Desconfianza por Fraude (core/reputation_commerce.py — Fase 3).
Cierra el bucle causal entre memoria persistente, Teoría de la Mente (ToM), difusión social y comercio:
1. Calcula la confianza real (trust_score ∈ [-1.0, +1.0]) directamente desde el Córtex del agente:
   - Aristas en el grafo relacional (GRATEFUL_TO, ALLIED_WITH, TRUSTS, SUSPECTS, DECEIVED_BY).
   - Hechos bi-temporales vigentes (estatus_confianza, alerta_estafa, reputacion_comercial).
   - Sospecha acumulada en TheoryOfMindEngine (suspicion_level, deceptions_detected_count).
2. Deriva una política comercial determinista (< 0.05 ms, 0 tokens):
   - TRUSTED_BENEFACTOR (trust >= +0.40): -20% descuento de gratitud y trato preferente.
   - FRIENDLY           (+0.15..+0.40):   -10% descuento vecinal.
   - NEUTRAL            (-0.20..+0.15):   precio estándar de mercado.
   - SUSPICIOUS         (-0.55..-0.20):   +30% recargo de riesgo + verificación de monedas.
   - BLACKLISTED_FRAUDSTER (trust <= -0.55): bloqueo comercial inmediato (0 tokens).
3. Registra actos reales de ayuda, estafa o comercio justo como recuerdos protegidos contra poda
   sináptica, actualizando CoreMemory (<human>), BiTemporalMemoryStore, grafo y ToM.
"""
from dataclasses import dataclass, asdict
from typing import Dict, Any, Optional, List, Tuple
import re


@dataclass
class CommercialPolicy:
    """Política comercial determinista derivada de la memoria y ToM del NPC."""
    npc_name: str
    interlocutor: str
    trust_score: float              # -1.0 a +1.0
    suspicion_level: float          # 0.0 a 1.0 (desde ToM)
    tier: str                       # TRUSTED_BENEFACTOR | FRIENDLY | NEUTRAL | SUSPICIOUS | BLACKLISTED_FRAUDSTER
    price_multiplier: float         # 0.80, 0.90, 1.00, 1.30, 0.0 (bloqueado)
    allow_trade: bool
    requires_coin_inspection: bool
    evidence_summary: str

    def to_dict(self) -> Dict[str, Any]:
        return asdict(self)


class SocialReputationEngine:
    """Árbitro causal de confianza, gratitud, desconfianza y reputación gremial."""

    POSITIVE_REL_WEIGHTS = {
        "GRATEFUL_TO": +0.65,
        "ALLIED_WITH": +0.40,
        "TRUSTS": +0.35,
        "FAMILY_OF": +0.55,
        "APPRENTICE_OF": +0.35,
        "INDEBTED_TO": +0.45,
    }
    NEGATIVE_REL_WEIGHTS = {
        "DECEIVED_BY": -0.75,
        "SUSPECTS": -0.50,
        "HOSTILE_TO": -0.70,
        "SCAMMED_BY": -0.80,
    }

    @classmethod
    def evaluate_commercial_policy(cls,
                                   agent_obj: Optional[Any],
                                   cortex: Optional[Any],
                                   interlocutor_name: str = "Aventurero",
                                   continuity: Optional[Any] = None,
                                   region: Optional[str] = None,
                                   family_name: Optional[str] = None) -> CommercialPolicy:
        """
        Evalúa en < 0.05 ms la confianza real de un NPC hacia un interlocutor y devuelve
        su política comercial determinista, acoplando memoria, ToM, reputación regional y familiar.
        """
        npc_name = getattr(agent_obj, "name", None) or getattr(cortex, "agent_name", "NPC")
        target_low = (interlocutor_name or "Aventurero").strip().lower()
        score = 0.0
        evidences: List[str] = []

        # 1. Grafo de relaciones en VanguardCognitiveCortex
        if cortex and hasattr(cortex, "relations"):
            for rel in cortex.relations:
                if rel.target_entity.strip().lower() != target_low:
                    continue
                rtype = (rel.relation_type or "").upper()
                if rtype in cls.POSITIVE_REL_WEIGHTS:
                    delta = cls.POSITIVE_REL_WEIGHTS[rtype] * max(0.35, abs(rel.weight))
                    score += delta
                    evidences.append(f"grafo:{rtype}({delta:+.2f})")
                elif rtype in cls.NEGATIVE_REL_WEIGHTS:
                    delta = cls.NEGATIVE_REL_WEIGHTS[rtype] * max(0.35, abs(rel.weight))
                    score += delta
                    evidences.append(f"grafo:{rtype}({delta:+.2f})")
                elif rel.sentiment:
                    delta = rel.sentiment * 0.25
                    score += delta
                    evidences.append(f"sentimiento({delta:+.2f})")

        # 2. Hechos bi-temporales vigentes sobre el interlocutor
        if cortex and hasattr(cortex, "bi_temporal"):
            current_facts = cortex.bi_temporal.query_current_facts()
            for f in current_facts:
                if f.subject.strip().lower() != target_low:
                    continue
                pred_low = f.predicate.lower()
                val_low = f.object_value.lower()
                src_factor = 0.40 if f.source_type == "social_transmission" else 1.0
                if pred_low == "alerta_estafa" or "estafador" in val_low or "monedas_falsas" in val_low or "engaño" in val_low:
                    delta = -0.45 * src_factor
                    score += delta
                    tag_src = f"rumor({f.source_agent})" if f.source_type == "social_transmission" else "directo"
                    evidences.append(f"bitemporal:estafa_{tag_src}({delta:+.2f})")
                elif pred_low in ("estatus_confianza", "reputacion_comercial") and any(
                    k in val_low for k in ("benefactor", "gratitud", "honrado", "confiable", "aliado")
                ):
                    delta = +0.42 * src_factor
                    score += delta
                    evidences.append(f"bitemporal:gratitud({delta:+.2f})")

        # 3. Teoría de la Mente (sospecha y engaños detectados)
        suspicion = 0.0
        if agent_obj and hasattr(agent_obj, "sheet") and hasattr(agent_obj.sheet, "tom"):
            tom_models = getattr(agent_obj.sheet.tom, "mental_models", {}) or {}
            tom_model = tom_models.get(target_low)
            if tom_model is None:
                for k, m in tom_models.items():
                    if k.lower() == target_low:
                        tom_model = m
                        break
            if tom_model is not None:
                suspicion = float(getattr(tom_model, "suspicion_level", 0.0))
                deceptions = len(getattr(tom_model, "detected_deceptions", []) or [])
                if suspicion > 0.15 or deceptions > 0:
                    excess_susp = max(0.0, suspicion - 0.10)
                    delta = -(excess_susp * 0.45 + min(0.25, deceptions * 0.12))
                    score += delta
                    evidences.append(f"ToM:sospecha={suspicion:.2f}({delta:+.2f})")

        # 4. Reputación regional/comunitaria y reputación familiar heredada (PFC §11.3, §12.2)
        if continuity is not None and hasattr(continuity, "get_effective_reputation"):
            rep_info = continuity.get_effective_reputation(
                entity_name=interlocutor_name,
                region=region,
                family_name=family_name,
            )
            rep_delta = float(rep_info.get("commercial_bias", 0.0))
            if abs(rep_delta) >= 0.02:
                score += rep_delta
                evidences.append(f"reputacion({rep_info.get('source', 'regional')}:{rep_delta:+.2f})")

        trust = round(max(-1.0, min(1.0, score)), 3)

        if trust <= -0.55:
            tier = "BLACKLISTED_FRAUDSTER"
            mult = 0.0
            allow = False
            inspect_coins = True
        elif trust <= -0.20:
            tier = "SUSPICIOUS"
            mult = 1.30
            allow = True
            inspect_coins = True
        elif trust >= 0.40:
            tier = "TRUSTED_BENEFACTOR"
            mult = 0.80
            allow = True
            inspect_coins = False
        elif trust >= 0.15:
            tier = "FRIENDLY"
            mult = 0.90
            allow = True
            inspect_coins = False
        else:
            tier = "NEUTRAL"
            mult = 1.00
            allow = True
            inspect_coins = False

        summary = "; ".join(evidences) if evidences else "Sin precedentes notables; trato estándar."
        return CommercialPolicy(
            npc_name=npc_name,
            interlocutor=interlocutor_name,
            trust_score=trust,
            suspicion_level=round(suspicion, 3),
            tier=tier,
            price_multiplier=mult,
            allow_trade=allow,
            requires_coin_inspection=inspect_coins,
            evidence_summary=summary,
        )

    @classmethod
    def record_player_deed(cls,
                           agent_obj: Any,
                           interlocutor_name: str,
                           deed_type: str,
                           description: str,
                           current_tick: int = 0,
                           silver_amount: float = 0.0) -> Dict[str, Any]:
        """
        Registra un acto causal del jugador sobre un NPC ('help_aid', 'scam_fraud', 'fair_trade'),
        actualizando de forma coherente las 6 capas del Córtex, PAD y TheoryOfMindEngine.
        """
        cortex = getattr(agent_obj.memory, "cortex", None)
        if not cortex:
            return {"success": False, "error": "El agente no tiene VanguardCognitiveCortex activo."}

        deed_norm = deed_type.strip().lower()
        player = interlocutor_name.strip() or "Aventurero"
        desc = description.strip()

        if deed_norm in ("help", "help_aid", "ayuda", "gratitud"):
            # 1. Recuerdo episódico protegido contra poda sináptica a largo plazo
            mem_item = cortex.record_event(
                event_text=(
                    f"Hito de gratitud (T-{current_tick}): {player} me ayudó de forma decisiva — {desc}"
                    + (f" ({silver_amount:.0f} Monedas de Plata)." if silver_amount > 0 else ".")
                ),
                tick=current_tick,
                importance=0.95,
                valence=+0.88,
                entities=[agent_obj.name, player, "gratitud", "ayuda"],
                provenance="direct_experience",
                source_agent=player,
            )
            mem_item.metadata["protected_landmark"] = True
            mem_item.metadata["deed_type"] = "help_aid"

            # 2. Hechos bi-temporales vigentes
            cortex.bi_temporal.assert_fact(
                subject=player,
                predicate="estatus_confianza",
                object_value="benefactor_confiable",
                tick=current_tick,
                source_type="direct_observation",
                source_agent=agent_obj.name,
                confidence=0.98,
                tags=["reputacion", "confianza", "gratitud"],
            )
            cortex.bi_temporal.assert_fact(
                subject=player,
                predicate="reputacion_comercial",
                object_value=f"gratitud_por_ayuda ({desc[:70]})",
                tick=current_tick,
                source_type="direct_observation",
                source_agent=agent_obj.name,
                confidence=0.96,
                tags=["reputacion", "comercio", "gratitud"],
            )

            # 3. Grafo relacional
            cortex.add_entity_relation(
                source_entity=agent_obj.name,
                target_entity=player,
                relation_type="GRATEFUL_TO",
                weight=0.92,
                sentiment=+0.88,
                tick=current_tick,
                notes=f"Ayuda recibida en T-{current_tick}: {desc[:80]}",
            )

            # 4. CoreMemory (<human>) protegido y compacto
            cortex.core_memory.append(
                label="human",
                content=f"- [GRATITUD T-{current_tick}] {player} me ayudó ({desc[:75]}). Trato preferente y descuento.",
            )

            # 5. Emoción PAD + Teoría de la Mente + plata si hubo aporte
            if silver_amount > 0:
                agent_obj.sheet.inventory.silver_coins = round(
                    agent_obj.sheet.inventory.silver_coins + silver_amount, 2
                )
            agent_obj.sheet.emotions.apply_emotional_event(
                delta_pleasure=+0.38, delta_arousal=+0.08, delta_dominance=+0.10,
                label="Gratitud profunda hacia un aliado"
            )
            tom_m = agent_obj.sheet.tom.get_or_create_model(player)
            tom_m.suspicion_level = round(max(0.0, tom_m.suspicion_level - 0.50), 3)
            tom_m.inferred_role_intent = f"Aliado honrado que me ayudó ({desc[:55]})"

            npc_reaction = (
                f"No olvidaré lo que has hecho hoy por mí, {player}. Mientras siga al frente de mi oficio "
                f"tendrás mi gratitud y un 20% de rebaja en cuanto necesites."
            )

        elif deed_norm in ("scam", "scam_fraud", "estafa", "fraude", "engano"):
            # 1. Recuerdo episódico traumático de alta saliencia protegido
            mem_item = cortex.record_event(
                event_text=(
                    f"Hito de estafa (T-{current_tick}): {player} intentó estafarme — {desc}"
                    + (f" (perjuicio de {silver_amount:.0f} Monedas de Plata)." if silver_amount > 0 else ".")
                ),
                tick=current_tick,
                importance=0.97,
                valence=-0.92,
                entities=[agent_obj.name, player, "estafa", "monedas", "desconfianza"],
                provenance="direct_experience",
                source_agent=player,
            )
            mem_item.metadata["protected_landmark"] = True
            mem_item.metadata["deed_type"] = "scam_fraud"

            # 2. Hechos bi-temporales vigentes (se propagan por difusión social gremial)
            cortex.bi_temporal.assert_fact(
                subject=player,
                predicate="estatus_confianza",
                object_value="estafador_sospechoso",
                tick=current_tick,
                source_type="direct_observation",
                source_agent=agent_obj.name,
                confidence=0.99,
                tags=["reputacion", "alerta_estafa", "comercio"],
            )
            cortex.bi_temporal.assert_fact(
                subject=player,
                predicate="alerta_estafa",
                object_value=f"monedas_falsas_o_engano ({desc[:70]})",
                tick=current_tick,
                source_type="direct_observation",
                source_agent=agent_obj.name,
                confidence=0.99,
                tags=["alerta_estafa", "gremio", "comercio"],
            )

            # 3. Grafo relacional
            cortex.add_entity_relation(
                source_entity=agent_obj.name,
                target_entity=player,
                relation_type="DECEIVED_BY",
                weight=0.96,
                sentiment=-0.92,
                tick=current_tick,
                notes=f"Estafa en T-{current_tick}: {desc[:80]}",
            )

            # 4. CoreMemory (<human>)
            cortex.core_memory.append(
                label="human",
                content=f"- [ALERTA ESTAFA T-{current_tick}] {player} me engañó ({desc[:70]}). Desconfiar de sus monedas.",
            )

            # 5. Emoción PAD + Teoría de la Mente
            agent_obj.sheet.emotions.apply_emotional_event(
                delta_pleasure=-0.50, delta_arousal=+0.45, delta_dominance=+0.15,
                label="Indignación y desconfianza comercial"
            )
            tom_m = agent_obj.sheet.tom.get_or_create_model(player)
            tom_m.detected_deceptions.append({
                "statement": desc[:100],
                "reason": "scam_fraud_deed",
                "tick": current_tick,
            })
            tom_m.suspicion_level = round(min(1.0, tom_m.suspicion_level + 0.65), 3)
            tom_m.inferred_role_intent = f"Estafador comercial ({desc[:55]})"

            npc_reaction = (
                f"¿Creías que no me daría cuenta, {player}? ¡Me has intentado timar! "
                f"No volveré a fiarme de tus monedas y avisaré a los demás mercaderes del valle."
            )

        else:
            # fair_trade: comercio honrado
            mem_item = cortex.record_event(
                event_text=f"Trato comercial honrado con {player} (T-{current_tick}): {desc}.",
                tick=current_tick,
                importance=0.62,
                valence=+0.30,
                entities=[agent_obj.name, player, "comercio"],
                provenance="direct_experience",
                source_agent=player,
            )
            cortex.add_entity_relation(
                source_entity=agent_obj.name,
                target_entity=player,
                relation_type="TRUSTS",
                weight=0.45,
                sentiment=+0.30,
                tick=current_tick,
                notes=f"Comercio limpio en T-{current_tick}",
            )
            agent_obj.sheet.emotions.apply_emotional_event(
                delta_pleasure=+0.12, delta_arousal=-0.03, delta_dominance=+0.05
            )
            npc_reaction = f"Trato limpio y justo, {player}. Da gusto comerciar con gente seria."

        policy = cls.evaluate_commercial_policy(agent_obj, cortex, player)
        return {
            "success": True,
            "npc": agent_obj.name,
            "interlocutor": player,
            "deed_type": deed_norm,
            "tick": current_tick,
            "memory_id": mem_item.id,
            "npc_reaction": npc_reaction,
            "policy": policy.to_dict(),
        }

    @classmethod
    def detect_deed_in_dialogue(cls, message: str) -> Optional[Tuple[str, str]]:
        """Detecta actos explícitos de estafa o ayuda en lenguaje natural durante el chat."""
        msg_low = message.strip().lower()
        scam_patterns = (
            r"monedas?\s+falsas?",
            r"plata\s+falsa",
            r"no\s+pienso\s+pagar",
            r"te\s+(?:he\s+)?timad?o|te\s+enga[ñn]",
            r"me\s+llevo\s+esto\s+sin\s+pagar",
            r"cambiazo\s+de\s+monedas",
        )
        for pat in scam_patterns:
            if re.search(pat, msg_low):
                return ("scam_fraud", message.strip()[:120])

        help_patterns = (
            r"aqu[ií]\s+tienes\s+(?:la\s+plata|el\s+dinero|los\s+sacos)",
            r"te\s+pago\s+(?:tu\s+)?deuda|saldo\s+tu\s+deuda",
            r"te\s+ayudo\s+con\s+(?:tu|el|la|los)",
            r"te\s+he\s+tra[ií]do\s+(?:harina|trigo|le[ñn]a|suministros|provisiones|herramientas)",
        )
        for pat in help_patterns:
            if re.search(pat, msg_low):
                return ("help_aid", message.strip()[:120])

        return None
