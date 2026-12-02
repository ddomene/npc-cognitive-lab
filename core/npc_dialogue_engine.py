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
from core.llm_client import call_structured_json


class EmergentNPCDialogueEngine:
    """Orquesta conversaciones multi-turno ancladas en la memoria y psique real de cada NPC."""

    @staticmethod
    def _extract_speaker_grounding(agent: Optional[Any], npc_dict: Dict[str, Any],
                                   other_name: str, query_hint: str, current_tick: int,
                                   fast_background: bool = False) -> Dict[str, Any]:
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
                # 1. Recuperar memoria más relevante por RRF (en charlas de fondo evita ONNX síncrono por turno)
                rrf = cortex.retrieve_hybrid_detailed(
                    query=f"{other_name} {query_hint} {hobby}",
                    current_tick=current_tick,
                    current_valence=agent.sheet.emotions.current_pad.pleasure,
                    modal_filter=["EVENT", "REFLECTION", "FACT", "SKILL", "DIALOGUE"],
                    top_k=3,
                    ablation_flags={"use_vector": not fast_background},
                    embed_missing_lazy=False,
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

    @staticmethod
    def _clean_clause(text: str, max_len: int = 110, lower_first: bool = True) -> str:
        """Limpia puntuación redundante (evita '..') y ajusta la mayúscula inicial al incrustar en una frase."""
        s = " ".join((text or "").strip().split()).rstrip(".!? ")
        if not s:
            return ""
        if len(s) > max_len:
            s = s[:max_len].rsplit(" ", 1)[0].rstrip(",;: ")
        if lower_first and len(s) >= 2 and s[0].isupper() and not s[1].isupper():
            # Preservar nombres propios frecuentes de lugares/entidades
            first_word = s.split()[0]
            if first_word not in ("Aethelgard", "Bahiagris", "Oakhaven", "Peña", "Valia", "Bruno", "Tressa", "Julian", "El"):
                s = s[0].lower() + s[1:]
        return s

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
                         allow_llm: bool = False,
                         kinship: Optional[Any] = None,
                         social_bonds: Optional[Any] = None) -> Dict[str, Any]:
        """
        Genera un diálogo multi-turno (3 turnos) genuinamente anclado en los recuerdos RRF,
        aspiraciones, hobbies, parentesco real, vínculos afectivos y lecciones ExpeL de ambos NPCs.
        """
        name_a = npc_a["name"]
        name_b = npc_b["name"]
        seed_hint = diffused_summary.content if diffused_summary else f"{location_name} {weather_name}"

        fast_bg = not allow_llm
        g_a = cls._extract_speaker_grounding(ag_a, npc_a, name_b, seed_hint, current_tick, fast_background=fast_bg)
        g_b = cls._extract_speaker_grounding(ag_b, npc_b, name_a, g_a["recent_memory"] or seed_hint, current_tick, fast_background=fast_bg)

        # Fase 7: Enriquecer postura relacional con parentesco exacto y vínculo afectivo real
        rel_ab = kinship.get_relationship(name_a, name_b) if kinship is not None else {"code": "none", "label_es": ""}
        rel_ba = kinship.get_relationship(name_b, name_a) if kinship is not None else {"code": "none", "label_es": ""}
        bd_ab = social_bonds.get_bond(name_a, name_b) if social_bonds is not None else None
        if rel_ab["code"] != "none":
            g_a["relation_stance"] = f"familiar ({rel_ba['label_es']})"
            g_b["relation_stance"] = f"familiar ({rel_ab['label_es']})"
        elif bd_ab is not None and bd_ab.stage not in ("stranger", "acquaintance"):
            g_a["relation_stance"] = f"vínculo {bd_ab.stage} (afinidad {bd_ab.affinity:+.2f})"
            g_b["relation_stance"] = f"vínculo {bd_ab.stage} (afinidad {bd_ab.affinity:+.2f})"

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
            llm_res = call_structured_json(llm_client, prompt, max_tokens=280, task_type="npc_dialogue")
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

        # Camino 2: Síntesis cognitiva diversificada (4 registros discursivos) anclada en recuerdos/aspiraciones/lecciones reales
        if not turns:
            variant = (sum(ord(c) for c in (name_a + name_b)) + (current_tick // 4)) % 4
            asp_a = cls._clean_clause(g_a["aspiration"], max_len=95)
            asp_b = cls._clean_clause(g_b["aspiration"], max_len=90)
            hob_a = cls._clean_clause(g_a["hobby"], max_len=65)
            hob_b = cls._clean_clause(g_b["hobby"], max_len=65)
            mem_a = cls._clean_clause(g_a["recent_memory"], max_len=115)
            mem_b = cls._clean_clause(g_b["recent_memory"], max_len=110)
            les_a = cls._clean_clause(g_a["expel_lesson"], max_len=115)
            les_b = cls._clean_clause(g_b["expel_lesson"], max_len=110)
            fact_b = cls._clean_clause(g_b["top_fact"], max_len=105)

            # Turno 1 (A inicia desde difusión social, lección ExpeL, recuerdo RRF o aspiración/afición)
            if diffused_summary:
                d_txt = cls._clean_clause(diffused_summary.content, max_len=110, lower_first=False)
                topic_desc = f"{diffused_summary.knowledge_type.lower()}: {d_txt[:65]}"
                t1_stage = f"(baja la voz acercándose a {name_b} con trato {g_a['relation_stance']})"
                t1_text = f"{name_b}, conviene que sepas esto cuanto antes: {d_txt}."
            elif les_a:
                topic_desc = f"aprendizaje práctico ({g_a['role']})"
                openers = [
                    (f"(se sacude el polvo tras su labor de {g_a['role']})", f"{name_b}, la práctica de estos días me dejó una regla clara: {les_a}."),
                    (f"(comenta con tono experimentado a {name_b})", f"Si algo confirmé trabajando como {g_a['role'].lower()}, {name_b}, es que {les_a}."),
                    (f"(toma aliento en {location_name} mirando a {name_b})", f"Te cuento un aprendizaje útil de mi oficio, {name_b}: {les_a}."),
                    (f"(intercambia notas prácticas con {name_b})", f"No sé si te pasó lo mismo, {name_b}, pero en mi taller comprobé que {les_a}."),
                ]
                t1_stage, t1_text = openers[variant]
            elif mem_a:
                topic_desc = f"vivencia reciente de {name_a}"
                openers = [
                    (f"(rememora su jornada mirando alrededor de {location_name})", f"Todavía le doy vueltas a lo de hoy, {name_b}: {mem_a}."),
                    (f"(saluda a {name_b} compartiendo lo vivido)", f"{name_b}, menuda jornada llevamos; hace poco me tocó vivir que {mem_a}."),
                    (f"(apoya las manos con naturalidad frente a {name_b})", f"Te pongo al día, {name_b}: hoy me llamó la atención que {mem_a}."),
                    (f"(comenta sin prisas con {name_b})", f"Entre una cosa y otra en {location_name}, {name_b}, sigo pensando en cómo {mem_a}."),
                ]
                t1_stage, t1_text = openers[variant]
            else:
                topic_desc = f"metas y oficio ({g_a['hobby'][:40]})"
                openers = [
                    (f"(observa {location_name} mientras descansa del oficio)", f"{name_b}, últimamente intento equilibrar la faena con {hob_a}, sin perder de vista {asp_a}."),
                    (f"(conversa distendidamente con {name_b})", f"¿Cómo llevas la semana, {name_b}? Yo despejo la mente con {hob_a}, pero mi meta sigue siendo {asp_a}."),
                    (f"(habla con franqueza desde su labor de {g_a['role']})", f"Te confieso algo, {name_b}: más allá de sacar el día en {location_name}, me ilusiona {asp_a}."),
                    (f"(mira el cielo de {weather_name.lower()} antes de dirigirse a {name_b})", f"Con este {weather_name.lower()}, {name_b}, agradezco tener {hob_a} y la firme idea de {asp_a}."),
                ]
                t1_stage, t1_text = openers[variant]

            # Turno 2 (B responde contrastando con SU propia lección, recuerdo, hecho o aspiración)
            if les_b:
                replies = [
                    (f"(asiente sopesando el aviso como {g_b['role']})", f"Tiene mucho sentido, {name_a}; en mi propia faena comprobé que {les_b}."),
                    (f"(responde con convicción desde su experiencia)", f"Lo suscribo palabra por palabra, {name_a}: a mí me salvó aplicar que {les_b}."),
                    (f"(inclina la cabeza en gesto de acuerdo)", f"Buen consejo, {name_a}; justo hoy confirmé en mi oficio que {les_b}."),
                    (f"(contrasta su propia práctica con la de {name_a})", f"Coincido contigo, {name_a}; la experiencia enseña pronto que {les_b}."),
                ]
                t2_stage, t2_text = replies[variant]
            elif mem_b and mem_b != mem_a:
                replies = [
                    (f"(enlaza lo oído con un recuerdo propio reciente)", f"Pues mira qué coincidencia, {name_a}: hace poco viví algo parecido cuando {mem_b}."),
                    (f"(responde con atención genuina)", f"Te entiendo bien, {name_a}; yo mismo tengo fresco lo de hoy: {mem_b}."),
                    (f"(frunce ligeramente el ceño al recordar)", f"Eso encaja con lo que vi antes, {name_a}: {mem_b}."),
                    (f"(asiente aportando su propia vivencia)", f"No me extraña nada, {name_a}; en mi turno pasó justo que {mem_b}."),
                ]
                t2_stage, t2_text = replies[variant]
            elif fact_b:
                t2_stage = f"(contrasta el comentario con los datos que recuerda como {g_b['role']})"
                t2_text = f"Bien visto, {name_a}; ten presente también que {fact_b}."
            else:
                replies = [
                    (f"(responde con cercanía desde su labor de {g_b['role']})", f"Me alegra oírte con ese empuje, {name_a}; yo por mi parte busco {asp_b} mientras reservo un rato para {hob_b}."),
                    (f"(sonríe brevemente en {location_name})", f"Cada uno lleva su empeño, {name_a}: el mío pasa por {asp_b}, y {hob_b} me ayuda a no perder el pulso."),
                    (f"(asiente comprensivo hacia {name_a})", f"Ojalá lo logres, {name_a}; en mi caso sigo centrado en {asp_b} cuando termino la jornada."),
                    (f"(comparte su perspectiva sin rodeos)", f"Tiene mérito sostener eso hoy, {name_a}; a mí me mueve {asp_b} y despejarme con {hob_b}."),
                ]
                t2_stage, t2_text = replies[variant]

            # Turno 3 (A cierra integrando la perspectiva de B y el contexto actual)
            closers = [
                (f"(asiente despidiéndose bajo un cielo de {weather_name.lower()})", f"Nos viene bien intercambiar pareceres así, {name_b}; seguimos en contacto si surge novedad."),
                (f"(recoge sus enseres mirando a {name_b})", f"Gracias por el punto de vista, {name_b}; volveré a mi labor con eso en mente."),
                (f"(estrecha el gesto cordial con {name_b})", f"Me quedo con tu consejo, {name_b}; a ver si este {weather_name.lower()} nos da tregua en {location_name}."),
                (f"(se incorpora dispuesto a seguir la jornada)", f"Trato hecho, {name_b}; si cambia algo en el gremio o en los caminos, nos avisamos enseguida."),
            ]
            t3_stage, t3_text = closers[variant]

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
                lazy_embed=fast_bg,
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
                lazy_embed=fast_bg,
            )
            ag_b.drives.satisfy_social(0.25)

        return {
            "topic": topic_desc,
            "engine_used": engine_used,
            "turns": turns,
            "grounding_a": {"hobby": g_a["hobby"], "has_memory": bool(g_a["recent_memory"]), "has_lesson": bool(g_a["expel_lesson"])},
            "grounding_b": {"hobby": g_b["hobby"], "has_memory": bool(g_b["recent_memory"]), "has_lesson": bool(g_b["expel_lesson"])},
        }
