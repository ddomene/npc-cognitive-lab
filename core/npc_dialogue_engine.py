"""
Motor de Diálogos Emergentes Multi-Turno NPC-NPC (core/npc_dialogue_engine.py — Fase 4).
Inspirado en Lyfe Agents (arXiv:2310.02172) y Concordia (arXiv:2312.03664):
- Elimina por completo las plantillas fijas genéricas en conversaciones entre NPCs.
- Cada participante recupera SUS propios recuerdos relevantes vía RRF 5-canales, sus sueños y
  esperanzas (psyche.dreams_and_hopes), su afición (hobby), sus lecciones ExpeL aprendidas
  en el oficio y su postura relacional real hacia el interlocutor.
- En Tier 1 con LLM local activo genera un intercambio multi-turno natural anclado en esa memoria;
  en modo offline realiza síntesis cognitiva verificable a partir de hechos, recuerdos, aspiraciones
  y aficiones reales de cada agente, registrando el diálogo en ambos córtex (con enlace A-MEM).
"""
from typing import Any, Dict, List, Optional

from core.experiential_learning import ExperientialLearningEngine


class EmergentNPCDialogueEngine:
    """Orquesta conversaciones multi-turno ancladas en la memoria y psique real de cada NPC."""

    @staticmethod
    def _extract_speaker_grounding(agent: Optional[Any], npc_dict: Dict[str, Any],
                                   other_name: str, query_hint: str, current_tick: int) -> Dict[str, Any]:
        """Extrae el estado cognitivo real de un hablante para fundamentar sus intervenciones."""
        name = npc_dict.get("name", getattr(agent, "name", "NPC"))
        role = npc_dict.get("role", getattr(agent, "role", "Habitante"))
        hobby = npc_dict.get("hobby", "sus labores cotidianas")
        aspiration = ""
        recent_memory = ""
        expel_lesson = ""
        relation_stance = "vecinal"
        top_fact = ""

        if agent is not None:
            if hasattr(agent.sheet, "psyche"):
                dreams = getattr(agent.sheet.psyche, "dreams_and_hopes", []) or []
                aspiration = dreams[0] if dreams else getattr(agent.sheet.psyche, "existential_longing", "")
            cortex = getattr(agent.memory, "cortex", None)
            if cortex:
                # 1. Recuperar memoria más relevante por RRF 5-canales
                rrf = cortex.retrieve_hybrid_detailed(
                    query=f"{other_name} {query_hint} {hobby}",
                    current_tick=current_tick,
                    current_valence=agent.sheet.emotions.current_pad.pleasure,
                    modal_filter=["EVENT", "REFLECTION", "FACT", "SKILL", "DIALOGUE"],
                    top_k=3,
                )
                if rrf:
                    recent_memory = rrf[0]["item"].content

                # 2. Lecciones ExpeL aprendidas de la práctica
                lessons = ExperientialLearningEngine.get_active_lessons(cortex, limit=2)
                if lessons:
                    expel_lesson = lessons[-1]

                # 3. Hecho bi-temporal vigente más relevante
                facts = cortex.bi_temporal.query_current_facts()
                if facts:
                    non_triv = [f for f in facts if f.predicate not in ("oficio_oficial", "residencia_habitual")]
                    chosen_f = non_triv[-1] if non_triv else facts[-1]
                    top_fact = f"{chosen_f.subject} {chosen_f.predicate} {chosen_f.object_value}"

                # 4. Relación afectiva con el otro NPC
                for rel in cortex.relations:
                    if rel.target_entity.lower() == other_name.lower():
                        if rel.sentiment >= 0.3:
                            relation_stance = f"aliado cercano ({rel.relation_type})"
                        elif rel.sentiment <= -0.3:
                            relation_stance = f"desconfiado ({rel.relation_type})"
                        else:
                            relation_stance = f"conocido ({rel.relation_type})"
                        break
        else:
            aspiration = npc_dict.get("existential_longing", f"perfeccionar su oficio de {role}")

        return {
            "name": name,
            "role": role,
            "hobby": hobby,
            "aspiration": aspiration.strip(),
            "recent_memory": recent_memory.strip(),
            "expel_lesson": expel_lesson.strip(),
            "top_fact": top_fact.strip(),
            "relation_stance": relation_stance,
        }

    @classmethod
    def conduct_dialogue(cls,
                         npc_a: Dict[str, Any],
                         npc_b: Dict[str, Any],
                         ag_a: Optional[Any],
                         ag_b: Optional[Any],
                         location_name: str,
                         weather_name: str,
                         current_tick: int,
                         diffused_summary: Optional[Any] = None,
                         llm_client: Optional[Any] = None,
                         allow_llm: bool = False) -> Dict[str, Any]:
        """
        Genera un diálogo multi-turno (3 turnos) genuinamente anclado en los recuerdos RRF,
        aspiraciones, hobbies y lecciones ExpeL de ambos NPCs, y lo registra en sus córtex.
        """
        name_a = npc_a["name"]
        name_b = npc_b["name"]
        seed_hint = diffused_summary.content if diffused_summary else f"{location_name} {weather_name}"

        g_a = cls._extract_speaker_grounding(ag_a, npc_a, name_b, seed_hint, current_tick)
        g_b = cls._extract_speaker_grounding(ag_b, npc_b, name_a, g_a["recent_memory"] or seed_hint, current_tick)

        turns: List[Dict[str, str]] = []
        engine_used = "cognitive_memory_synthesis"
        topic_desc = ""

        # Camino 1: Generación multi-turno con LLM local (solo si está online y permitido en Tier 1)
        if allow_llm and llm_client and getattr(llm_client, "enable_local_llm", False) and hasattr(llm_client, "request_structured_json"):
            prompt = (
                f"Genera un diálogo natural de 3 turnos en español entre {name_a} ({g_a['role']}) y {name_b} ({g_b['role']}) "
                f"en '{location_name}' (clima: {weather_name}).\n"
                f"Estado real de {name_a}: recuerdo='{g_a['recent_memory'][:120]}', anhelo='{g_a['aspiration'][:90]}', "
                f"afición='{g_a['hobby']}', lección='{g_a['expel_lesson'][:90]}', relación='{g_a['relation_stance']}'.\n"
                f"Estado real de {name_b}: recuerdo='{g_b['recent_memory'][:120]}', anhelo='{g_b['aspiration'][:90]}', "
                f"afición='{g_b['hobby']}', lección='{g_b['expel_lesson'][:90]}', relación='{g_b['relation_stance']}'.\n"
                + (f"Noticia compartida ahora: {diffused_summary.content}\n" if diffused_summary else "")
                + "Devuelve JSON estricto:\n"
                "{\"topic\":\"tema concreto en <=6 palabras\",\"turns\":[{\"speaker\":\""
                + name_a + "\",\"stage\":\"(acotación)\",\"text\":\"1 frase natural\"},{\"speaker\":\""
                + name_b + "\",\"stage\":\"(acotación)\",\"text\":\"1 frase\"},{\"speaker\":\""
                + name_a + "\",\"stage\":\"(acotación)\",\"text\":\"1 frase de cierre\"}]}"
            )
            llm_res = llm_client.request_structured_json(prompt, max_tokens=280)
            if isinstance(llm_res, dict) and isinstance(llm_res.get("turns"), list) and len(llm_res["turns"]) >= 2:
                turns = [
                    {
                        "speaker": str(t.get("speaker", name_a)),
                        "stage": str(t.get("stage", "(habla con naturalidad)")),
                        "text": str(t.get("text", "")).strip(),
                    }
                    for t in llm_res["turns"][:3]
                    if str(t.get("text", "")).strip()
                ]
                topic_desc = str(llm_res.get("topic", "")).strip()
                engine_used = "local_llm_multi_turn"

        # Camino 2: Síntesis cognitiva estrictamente anclada en recuerdos/aspiraciones/lecciones reales (cero plantillas genéricas)
        if not turns:
            # Turno 1 (A inicia desde su transmisión social, lección ExpeL, recuerdo RRF o aspiración real)
            if diffused_summary:
                topic_desc = f"{diffused_summary.knowledge_type.lower()}: {diffused_summary.content[:65]}"
                t1_stage = f"(se acerca a {name_b} con actitud {g_a['relation_stance']})"
                t1_text = f"{name_b}, acabo de verificar algo clave para nuestro gremio: {diffused_summary.content}."
            elif g_a["expel_lesson"]:
                topic_desc = f"experiencia práctica ({g_a['role']})"
                t1_stage = f"(hace una pausa tras su labor de {g_a['role']} y comparte lo aprendido)"
                t1_text = f"{name_b}, la práctica reciente me enseñó una lección clara: {g_a['expel_lesson']}"
            elif g_a["recent_memory"]:
                topic_desc = f"vivencia reciente de {name_a}"
                t1_stage = f"(rememora con claridad su jornada en {location_name})"
                t1_text = f"No me quito de la cabeza lo de hoy, {name_b}: {g_a['recent_memory'][:125]}."
            else:
                topic_desc = f"anhelos y afición ({g_a['hobby']})"
                t1_stage = f"(observa {location_name} mientras piensa en {g_a['hobby']})"
                t1_text = f"{name_b}, entre el oficio y {g_a['hobby'].lower()}, sigo empeñado en {g_a['aspiration'][:95]}."

            # Turno 2 (B responde contrastando con SU propio recuerdo, lección o aspiración)
            if g_b["expel_lesson"]:
                t2_stage = f"(asiente sopesando el aviso desde su experiencia de {g_b['role']})"
                t2_text = f"Coincido, {name_a}; en mi propio oficio comprobé que {g_b['expel_lesson']}"
            elif g_b["recent_memory"] and g_b["recent_memory"] != g_a["recent_memory"]:
                t2_stage = f"(enlaza lo oído con un recuerdo propio reciente)"
                t2_text = f"Eso encaja con lo que viví hace poco, {name_a}: {g_b['recent_memory'][:115]}."
            elif g_b["top_fact"]:
                t2_stage = f"(contrasta el comentario con los datos que recuerda)"
                t2_text = f"Lo tendré presente, {name_a}; además conviene recordar que {g_b['top_fact']}."
            else:
                t2_stage = f"(responde con franqueza desde su vocación de {g_b['role']})"
                t2_text = f"Agradezco que lo compartas, {name_a}; cuando saque un rato para {g_b['hobby'].lower()} meditaré sobre {g_b['aspiration'][:85]}."

            # Turno 3 (A cierra integrando la perspectiva de B y el contexto ambiental actual)
            t3_stage = f"(asiente cerrando el acuerdo bajo un cielo de {weather_name.lower()})"
            if g_a["aspiration"]:
                t3_text = f"Me sirve tu criterio, {name_b}; seguiré adelante con {g_a['aspiration'][:80]} aprovechando el día."
            else:
                t3_text = f"Quedamos al tanto, {name_b}; si cambia el tiempo o el mercado, nos avisamos."

            turns = [
                {"speaker": name_a, "stage": t1_stage, "text": t1_text},
                {"speaker": name_b, "stage": t2_stage, "text": t2_text},
                {"speaker": name_a, "stage": t3_stage, "text": t3_text},
            ]

        if not topic_desc:
            topic_desc = f"intercambio cognitivo entre {name_a} y {name_b}"

        # Registrar el intercambio completo en los córtex de ambos agentes (con enlace A-MEM y satisfacción social)
        t_first = turns[0]["text"]
        t_reply = turns[1]["text"] if len(turns) > 1 else ""
        if ag_a and getattr(ag_a.memory, "cortex", None):
            ag_a.memory.cortex.record_dialogue(
                interlocutor=name_b,
                message_spoken=t_reply,
                my_reply=t_first,
                tick=current_tick,
                valence=0.22,
                topic=topic_desc[:50],
            )
            ag_a.drives.satisfy_social(0.25)
        if ag_b and getattr(ag_b.memory, "cortex", None):
            ag_b.memory.cortex.record_dialogue(
                interlocutor=name_a,
                message_spoken=t_first,
                my_reply=t_reply,
                tick=current_tick,
                valence=0.22,
                topic=topic_desc[:50],
            )
            ag_b.drives.satisfy_social(0.25)

        return {
            "topic": topic_desc,
            "engine_used": engine_used,
            "turns": turns,
            "grounding_a": {"hobby": g_a["hobby"], "has_memory": bool(g_a["recent_memory"]), "has_lesson": bool(g_a["expel_lesson"])},
            "grounding_b": {"hobby": g_b["hobby"], "has_memory": bool(g_b["recent_memory"]), "has_lesson": bool(g_b["expel_lesson"])},
        }
