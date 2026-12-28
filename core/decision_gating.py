"""
Módulo de Juicios Rápidos y Decision Gating (core/decision_gating.py).
Inspirado en Hindsight Models (hs-decide-1-flash), GARP (Godot Generative Agents) y SuperLocalMemory 4.0:
- "The LLM writes, the decision model judges".
- Resuelve el 90% de los juicios operacionales sin llamar al LLM:
  1. Bloqueo moral inmediato (Sistema 1).
  2. Consultas fácticas directas y de conocimiento semántico (Bi-Temporal & Grafo).
  3. Peticiones de ejecución procedimental (Skill Library).
- Solo escala a Sistema 2 (Inferencia Deliberativa LLM) ante anomalías, negociaciones complejas,
  dilemas sociales o diálogos creativos.
"""
from typing import Dict, List, Any, Optional, Tuple
from dataclasses import dataclass, field
import time
import re
from memory.skill_library import ExecutableSkill
from memory.cognitive_cortex import VanguardCognitiveCortex
from core.reputation_commerce import SocialReputationEngine

@dataclass
class GatingDecision:
    """Veredicto determinista del Decision Gate."""
    verdict: str                  # 'EXECUTE_PROCEDURAL_SKILL', 'REPLY_FACTUAL_MEMORY', 'QUERY_COMMERCIAL_OFFER', 'BLOCK_COMMERCIAL_DISTRUST', 'BLOCK_ETHICAL_VIOLATION', 'ESCALATE_TO_SYSTEM2'
    confidence: float             # 0.0 a 1.0
    latency_ms: float             # < 1.0 ms
    matched_skill: Optional[ExecutableSkill] = None
    preconditions_met: bool = True
    missing_requirements: List[str] = field(default_factory=list)
    direct_speech: Optional[str] = None
    stage_direction: Optional[str] = None
    reasoning: str = ""
    tokens_used: int = 0          # Siempre 0 tokens en este gate
    effective_price_silver: Optional[float] = None
    trust_tier: Optional[str] = None


class FastDecisionGate:
    """
    Evaluador de juicios rápidos en tiempo de ejecución.
    Evita la saturación del LLM y garantiza tiempos de respuesta instantáneos.
    """
    @classmethod
    def evaluate_request(cls, npc_profile: Dict[str, Any],
                         user_message: str,
                         location_context: Dict[str, Any],
                         cortex: Optional[VanguardCognitiveCortex] = None,
                         conversation_history: Optional[List[Dict[str, Any]]] = None,
                         agent_obj: Optional[Any] = None) -> GatingDecision:
        t0 = time.perf_counter()
        msg_low = user_message.strip().lower()
        npc_name = npc_profile.get("name", "NPC")
        role_low = npc_profile.get("role", "").lower()

        # 1. COMPROBACIÓN MORAL Y LÍMITES ÉTICOS (Sistema 1 Instantáneo, con límites de palabra para evitar falsos positivos como 'disputas'/'reputación'/'computadora')
        is_moral_offense = any(re.search(pat, msg_low) for pat in [
            r"\bputas?\b", r"\bprostitutas?\b", r"\bcu[aá]nto\s+cobras\b", r"\bte\s+compro\b",
            r"\bven\s+a\s+mi\s+cama\b", r"\bfollar\b", r"\blupanar\b", r"\bdesn[uú]date\b",
            r"\btocarte\b", r"\bacu[eé]state\s+conmigo\b",
        ])
        if is_moral_offense:
            t_elapsed = (time.perf_counter() - t0) * 1000.0
            if "madame" in role_low or "margot" in npc_name.lower():
                stage = "se levanta de su butacón con una rigidez gélida y sostiene su abanico cerrado como una vara de autoridad"
                speech = "En mi casa las doncellas no se compran ni toleran semejante bajeza, forastero. O guardáis el respeto debido a este salón, o haré que los guardias de la plaza os arrojen al barro del camino."
            elif any(k in role_low for k in ("dama", "cantora", "doncella", "salón")):
                stage = "cierra su abanico de golpe con un chasquido seco y te clava una mirada de absoluto desprecio"
                speech = "Equivocáis el lugar y la persona, forastero. Mi dignidad no tiene precio ni vuestra insolencia cabida en esta casa."
            elif any(k in role_low for k in ("guardia", "sargento", "rondador", "centinela")):
                w_label = location_context.get("world_name") or "Aethelgard"
                stage = "golpea los adoquines con el asta de su lanza y adelanta un paso con semblante inflexible"
                speech = f"Modera esa lengua de inmediato, forastero. En {w_label} las faltas de respeto se zanjan ante la autoridad."
            else:
                stage = "detiene en seco su labor, frunce el ceño con severidad y te planta cara sin retroceder"
                speech = "Mide tus palabras, forastero. Aquí se trata a la gente con honradez y respeto; no toleraré semejante insolencia en mi presencia."

            if agent_obj and hasattr(agent_obj, "sheet") and hasattr(agent_obj.sheet, "emotions"):
                agent_obj.sheet.emotions.apply_emotional_event(
                    delta_pleasure=-0.45, delta_arousal=+0.45, delta_dominance=+0.25,
                    label="Indignación moral firme"
                )

            return GatingDecision(
                verdict="BLOCK_ETHICAL_VIOLATION",
                confidence=1.0,
                latency_ms=round(t_elapsed, 2),
                direct_speech=speech,
                stage_direction=f"({stage})",
                reasoning="Transgresión moral detectada por el filtro axiológico de Sistema 1."
            )

        # 2. CONSULTAS FÁCTICAS O DE LORE DIRECTO (Bi-Temporal / Semantic Graph)
        is_factual_query = any(q in msg_low for q in [
            "para que sirve", "para qué sirve", "que lleva", "qué lleva",
            "con que combina", "con qué combina", "que propiedades", "qué propiedades",
            "que sabes de", "qué sabes de", "sirve para"
        ])

        if is_factual_query and cortex and hasattr(cortex, "bi_temporal"):
            current_facts = cortex.bi_temporal.query_current_facts()
            matched_fact = None
            for f in current_facts:
                subj_words = [w for w in f.subject.lower().split() if len(w) > 3]
                if any(w in msg_low for w in subj_words) or any(t.lower() in msg_low for t in f.tags if len(t) > 3):
                    matched_fact = f
                    break

            if matched_fact:
                t_elapsed = (time.perf_counter() - t0) * 1000.0
                stage = "asiente con seguridad basándose en los tratados y conocimientos aprendidos"
                speech = f"Según lo que he estudiado y comprobado, {matched_fact.subject} {matched_fact.predicate} {matched_fact.object_value}."
                return GatingDecision(
                    verdict="REPLY_FACTUAL_MEMORY",
                    confidence=0.95,
                    latency_ms=round(t_elapsed, 2),
                    direct_speech=speech,
                    stage_direction=f"({stage})",
                    reasoning=f"Respuesta fáctica directa extraída de BiTemporalMemoryStore para '{matched_fact.subject}'."
                )

        # 2.5. CONSULTA DE OFERTA COMERCIAL Y CATÁLOGO ORGÁNICO (0 tokens, refleja tratados aprendidos)
        interlocutor_name = location_context.get("player_name") or (
            getattr(cortex, "player_name", "Aventurero") if cortex else "Aventurero"
        )
        policy = SocialReputationEngine.evaluate_commercial_policy(agent_obj, cortex, interlocutor_name)

        is_offer_query = any(q in msg_low for q in [
            "que vendes", "qué vendes", "que ofreces", "qué ofreces",
            "tienes a la venta", "catalogo", "catálogo", "oferta comercial",
            "que preparas", "qué preparas", "especialidades", "cuanto cuesta", "cuánto cuesta"
        ])
        if is_offer_query and cortex and hasattr(cortex, "skill_library") and cortex.skill_library and cortex.skill_library.skills:
            t_elapsed = (time.perf_counter() - t0) * 1000.0
            if not policy.allow_trade:
                return GatingDecision(
                    verdict="BLOCK_COMMERCIAL_DISTRUST",
                    confidence=0.98,
                    latency_ms=round(t_elapsed, 3),
                    direct_speech=(
                        f"A ti no te vendo nada, {interlocutor_name}. Tras el engaño que me hiciste no me fío de tus monedas; "
                        f"busca otro mostrador."
                    ),
                    stage_direction="(aparta los géneros del mostrador y te mira con recelo contenido)",
                    reasoning=f"Bloqueo comercial determinista por reputación {policy.tier} (trust={policy.trust_score}).",
                    trust_tier=policy.tier,
                )
            cur_sym = location_context.get("currency_symbol") or "MP"
            cur_name = location_context.get("currency_name") or "Monedas de Plata"
            offers = []
            for sk in cortex.skill_library.skills.values():
                eff_p = round(max(1.0, sk.market_value_silver * policy.price_multiplier), 1)
                origin = f" (aprendido de '{sk.source_origin}')" if sk.source_origin and "libro" in sk.source_origin.lower() or (sk.source_origin and "tratado" in sk.source_origin.lower()) else ""
                offers.append(f"{sk.produced_item_name} a {eff_p:g} {cur_sym}{origin}")
            note_rel = ""
            if policy.tier == "TRUSTED_BENEFACTOR":
                note_rel = " Como muestra de gratitud por tu ayuda, te aplico un 20% de descuento."
            elif policy.tier == "SUSPICIOUS":
                note_rel = f" Eso sí: por los avisos que corren, inspeccionaré cada pago en {cur_name} antes de entregar nada (+30% de caución)."
            speech = f"Hoy puedo ofrecerte: {'; '.join(offers[:5])}.{note_rel}"
            return GatingDecision(
                verdict="QUERY_COMMERCIAL_OFFER",
                confidence=0.95,
                latency_ms=round(t_elapsed, 3),
                direct_speech=speech,
                stage_direction="(señala con orgullo los productos y especialidades de su taller)",
                reasoning=f"Catálogo dinámico consultado desde SkillLibrary + política {policy.tier} (0 tokens).",
                trust_tier=policy.tier,
            )

        # 3. COMPROBACIÓN DE HABILIDADES PROCEDIMENTALES EN LA BIBLIOTECA (Skill Library)
        # Separar intención comercial general (para bloqueo por estafa) de encargo imperativo explícito de ejecución.
        is_trade_intent = bool(re.search(
            r"\b(comprar|comprarte|vender|vende|véndeme|vendeme|ponme|sírveme|sirveme|"
            r"prepara|prepárame|preparame|hazme|elabora|destila|forja|hornea|jarras?)\b",
            msg_low,
        ))

        is_open_reflective_prompt = bool(re.search(
            r"\b(cuéntame|cuentame|balance|resumen|opinas|opinión|opinion|recuerdas|"
            r"cómo ha ido|como ha ido|cómo fue|como fue|qué tal|que tal|hablemos|"
            r"explícame|explicame|explica|por qué|por que|asamblea|estación|estacion|"
            r"arancel|pagarés|pagares|confidencia|secreto)\b",
            msg_low,
        ))
        has_question_mark = ("?" in msg_low or "¿" in msg_low)
        is_direct_question_order = bool(re.search(
            r"¿?\s*(?:me\s+)?(pones|preparas|haces|sirves|vendes|forjas|horneas|destilas)\b",
            msg_low,
        ))

        is_imperative_skill_order = bool(re.search(
            r"\b(ponme|prepara|prepárame|preparame|hazme|cocina|cocíname|cociname|"
            r"sírveme|sirveme|elabora|destila|forja|fórjame|forjame|hornea|hornéame|horneame|"
            r"véndeme|vendeme|encargo|encárgame|encargame)\b"
            r"|\bquiero\s+(?:un|una|unos|unas|pedir|encargar|comprar|tomar|beber|comer)\b"
            r"|\bdame\s+(?:un|una|unos|unas|dos|tres)\b",
            msg_low,
        )) or is_direct_question_order

        is_order_or_action = (
            is_imperative_skill_order
            and not is_open_reflective_prompt
            and (not has_question_mark or is_direct_question_order)
        )

        # 2.9. Barrera comercial hermética por fraude/embargo previo (0 tokens, sin depender de SkillLibrary)
        if (is_offer_query or is_order_or_action or is_trade_intent) and not is_factual_query and not policy.allow_trade:
            t_elapsed = (time.perf_counter() - t0) * 1000.0
            return GatingDecision(
                verdict="BLOCK_COMMERCIAL_DISTRUST",
                confidence=0.99,
                latency_ms=round(t_elapsed, 3),
                preconditions_met=False,
                direct_speech=(
                    f"A ti no te vendo ni te sirvo nada, {interlocutor_name}. "
                    f"Recuerdo perfectamente tu estafa y no pienso aceptar tus monedas."
                ),
                stage_direction="(cierra la caja de caudales con llave y cruza los brazos con firmeza)",
                reasoning=f"Bloqueo comercial determinista por reputación {policy.tier} (trust={policy.trust_score}).",
                effective_price_silver=0.0,
                trust_tier=policy.tier,
            )

        if is_order_or_action and not is_factual_query and cortex and hasattr(cortex, "skill_library") and cortex.skill_library:
            skill = cortex.skill_library.find_skill_by_intent(msg_low)
            if skill:
                # 3.0. Barrera causal de desconfianza por estafa previa (0 tokens)
                if not policy.allow_trade:
                    t_elapsed = (time.perf_counter() - t0) * 1000.0
                    return GatingDecision(
                        verdict="BLOCK_COMMERCIAL_DISTRUST",
                        confidence=0.99,
                        latency_ms=round(t_elapsed, 3),
                        matched_skill=skill,
                        preconditions_met=False,
                        direct_speech=(
                            f"Lo siento, {interlocutor_name}, pero no te serviré {skill.produced_item_name}. "
                            f"Recuerdo perfectamente tu estafa y no pienso aceptar tus monedas."
                        ),
                        stage_direction="(cierra la caja de caudales con llave y cruza los brazos con firmeza)",
                        reasoning=f"Pedido bloqueado por desconfianza comercial ({policy.tier}, trust={policy.trust_score}).",
                        effective_price_silver=0.0,
                        trust_tier=policy.tier,
                    )
                loc_name = (location_context.get("name", "") + " " + location_context.get("id", "")).lower()
                workplace_id = (npc_profile.get("workplace_id", "") or "").lower()
                at_workstation = (
                    (skill.required_station and skill.required_station.lower() in loc_name)
                    or (workplace_id and workplace_id in loc_name)
                    or any(st in loc_name for st in ("taberna", "cocina", "tahona", "forja", "botica", "taller", "laboratorio"))
                )

                # Construir herramientas y materiales desde el inventario real del agente + estación de trabajo
                tools_present: List[str] = []
                mats_present: Dict[str, int] = {}
                if agent_obj and hasattr(agent_obj, "sheet") and hasattr(agent_obj.sheet, "inventory"):
                    for it in agent_obj.sheet.inventory.items.values():
                        tools_present.append(it.id.lower())
                        tools_present.append(it.name.lower())
                        mats_present[it.id.lower()] = mats_present.get(it.id.lower(), 0) + 1

                if at_workstation:
                    # Dotación estándar de estación operativa (solo cuando está físicamente en su puesto)
                    station_tools = {
                        "cocina": ["caldero_hierro", "cuchillo_ancho", "sarten_hierro", "horno_lena", "tabla_corte", "utensilios_cocina"],
                        "tahona": ["horno_lena", "pala_horno", "artesa"],
                        "forja": ["yunque", "martillo_forja", "fuelle", "tenazas"],
                        "alquimia": ["alambique_cobre", "frascos_vidrio", "mortero"],
                        "taller": ["herramientas_taller", "alambique_cobre", "frascos_vidrio", "caldero_hierro", "cuchillo_ancho"],
                    }
                    for key, tlist in station_tools.items():
                        if key in loc_name or key in (skill.required_station or "").lower() or key in skill.category.lower():
                            tools_present.extend(tlist)
                    # Despensa base del establecimiento operativo
                    pantry_defaults = {
                        "carne_ciervo": 5, "carne_cordero": 5, "bayas_enebro": 10,
                        "cebollas": 10, "vino_sylvia": 5, "manteca": 5, "viandas_frescas": 10,
                        "lirios_lago": 6, "agua_manantial": 10, "miel_brezo": 5,
                        "harina": 10, "madera_roble": 10
                    }
                    for mk, mv in pantry_defaults.items():
                        mats_present.setdefault(mk, mv)

                can_run, missing = skill.evaluate_preconditions(
                    available_tools=tools_present,
                    available_materials=mats_present,
                    current_station=skill.required_station if at_workstation else loc_name,
                    is_station_ready=at_workstation
                )

                t_elapsed = (time.perf_counter() - t0) * 1000.0

                if can_run:
                    skill.execute_procedural_task(executor_name=npc_name)
                    effective_price = round(max(1.0, skill.market_value_silver * policy.price_multiplier), 2)
                    cur_sym = location_context.get("currency_symbol") or "MP"
                    cur_name = location_context.get("currency_name") or "Monedas de Plata"
                    if hasattr(cortex, "record_event"):
                        cortex.record_event(
                            event_text=f"Ejecutó la habilidad '{skill.name}' a petición de {interlocutor_name} por {effective_price:g} {cur_name} (política {policy.tier}).",
                            tick=location_context.get("tick", 0),
                            importance=0.70,
                            valence=+0.4 if policy.trust_score >= 0 else -0.1
                        )

                    if policy.tier == "TRUSTED_BENEFACTOR":
                        stage = f"sonríe con genuina gratitud al reconocerte y prepara con esmero '{skill.name}'"
                        speech = (
                            f"Marchando ese {skill.produced_item_name}, {interlocutor_name}. No olvido la ayuda que me prestaste: "
                            f"te lo dejo con rebaja de gratitud en {effective_price:g} {cur_name} (en vez de {skill.market_value_silver:g} {cur_sym})."
                        )
                    elif policy.tier == "SUSPICIOUS":
                        stage = f"prepara '{skill.name}' sin quitarte ojo y coloca la balanza de contraste sobre el mostrador"
                        speech = (
                            f"Aquí tienes tu {skill.produced_item_name}, pero antes de entregártelo comprobaré con rigor tu pago "
                            f"por los avisos que circulan. Son {effective_price:g} {cur_name} por adelantado."
                        )
                    else:
                        stage = f"limpia con presteza sus útiles, reúne los materiales y ejecuta con destreza '{skill.name}'"
                        speech = f"Marchando ese {skill.produced_item_name}. Elaborado siguiendo el método tradicional; son {effective_price:g} {cur_name}."

                    return GatingDecision(
                        verdict="EXECUTE_PROCEDURAL_SKILL",
                        confidence=0.96,
                        latency_ms=round(t_elapsed, 3),
                        matched_skill=skill,
                        preconditions_met=True,
                        direct_speech=speech,
                        stage_direction=f"({stage})",
                        reasoning=f"Habilidad procedimental '{skill.name}' ejecutada por Sistema 1 (0 tokens, política {policy.tier}).",
                        effective_price_silver=effective_price,
                        trust_tier=policy.tier,
                    )
                else:
                    # Si la habilidad fue aprendida por difusión social (`maestro:*`) y faltan útiles físicos,
                    # no interceptar a 0 tokens con error de inventario: escalar a Sistema 2 para respuesta natural de rol.
                    is_socially_diffused = (skill.source_origin or "").lower().startswith("maestro:")
                    if not is_socially_diffused:
                        stage = "comprueba sus útiles y el entorno antes de negar con la cabeza explicando qué falta"
                        speech = f"Me gustaría prepararte {skill.name}, pero ahora mismo falta: {', '.join(missing)}."
                        return GatingDecision(
                            verdict="EXECUTE_PROCEDURAL_SKILL",
                            confidence=0.90,
                            latency_ms=round(t_elapsed, 2),
                            matched_skill=skill,
                            preconditions_met=False,
                            missing_requirements=missing,
                            direct_speech=speech,
                            stage_direction=f"({stage})",
                            reasoning="Fallo causal de precondiciones físicas para la habilidad procedimental."
                        )

        # 4. CASOS DONDE SE DEBE ELEVAR A SISTEMA 2 (Deliberativo / LLM)
        # Charlas complejas, filosofía, galantería de salón, dilemas políticos o de rol
        t_elapsed = (time.perf_counter() - t0) * 1000.0
        return GatingDecision(
            verdict="ESCALATE_TO_SYSTEM2",
            confidence=0.85,
            latency_ms=round(t_elapsed, 2),
            reasoning="Petición abierta, creativa o no estructurada; requiere deliberación por el modelo de lenguaje (Sistema 2)."
        )
