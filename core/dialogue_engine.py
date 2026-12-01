"""
Motor de Diálogo Pragmático y Expresivo (DialogueEngine) para Aethelgard.
Evita el 'lore dumping' enciclopédico transformando el conocimiento en habla
coloquial modulada por el modelo PAD, la relación social y el oficio.
"""
from typing import Dict, Any, Optional
from core.character_sheet import CharacterSheet, KnowledgeNode


class DialogueEngine:
    """Generador pragmático de diálogo situacional entre habitantes de Aethelgard."""

    @staticmethod
    def formulate_utterance(speaker_sheet: CharacterSheet,
                            listener_sheet: CharacterSheet,
                            topic: str,
                            knowledge_node: Optional[KnowledgeNode] = None) -> Dict[str, Any]:
        speaker_name = speaker_sheet.identity.name
        listener_name = listener_sheet.identity.name
        pad = speaker_sheet.emotions.current_pad
        dossier = speaker_sheet.get_social_dossier(listener_name)

        topic_clean = topic.lower().strip()
        conversational_intent = "Conversación vecinal contextual"

        # 1. Bruno (Maestro Panadero de Oakhaven)
        if speaker_name == "Bruno" and any(k in topic_clean for k in ["pan", "masa madre", "ferment", "harina", "horno", "trigo"]):
            if pad.arousal > 0.65 and pad.pleasure < 0.0:
                conversational_intent = "Despachar con urgencia por el calor y la humedad del horno"
                stage_direction = "(se pasa el antebrazo por la frente mientras vigila la boca del horno de leña)"
                speech_text = (
                    f"Ahora no, {listener_name}, con esta humedad la masa se vuelve rebelde y tengo tres hornadas "
                    f"en el límite. Déjame sacar el centeno antes de que se arruine el trabajo del alba."
                )
            elif dossier.epistemic_trust < 0.4 or "tasador" in listener_sheet.current_role.lower() or "aduanas" in listener_sheet.current_role.lower():
                conversational_intent = "Defender la dignidad artesanal frente a presiones aduaneras"
                stage_direction = "(frunce el ceño, cruzándose de brazos enharinados)"
                speech_text = (
                    f"Mire, {listener_name}... en aduanas solo ven cifras y pagarés, pero el buen pan no admite atajos. "
                    f"Mi fermento madre lleva quince años vivo en esta tahona y no se vende por monedas de plata."
                )
            elif pad.pleasure > 0.3:
                conversational_intent = "Transmitir sabiduría artesanal con calidez"
                stage_direction = "(esboza una sonrisa paternal mientras sacude harina de su delantal)"
                speech_text = (
                    f"Verás, {listener_name}, el secreto del pan no es ningún conjuro: es paciencia. "
                    f"La masa madre reposa toda la noche al fresco hasta despertar el aroma del grano."
                )
            else:
                conversational_intent = "Compartir criterio de oficio con sobriedad"
                stage_direction = "(comprueba con los nudillos la corteza de una hogaza recién horneada)"
                speech_text = (
                    f"Te lo digo claro, {listener_name}: harina limpia, leña seca de roble y veinticuatro horas de reposo. "
                    f"Quien prometa buen pan con prisas, engaña al comprador."
                )

        # 2. Guy (Ciudadano Despierto de la Isla en Aethelgard)
        elif speaker_name == "Guy":
            if pad.dominance > 0.2:
                conversational_intent = "Asertividad consciente y apertura filosófica"
                stage_direction = "(observa el horizonte marino con serenidad lúcida)"
                speech_text = (
                    f"He dejado de aceptar las rutinas sin preguntar, {listener_name}. "
                    f"Lo que ocurra con {topic} depende de nuestras elecciones libres, no de la costumbre ciega."
                )
            else:
                conversational_intent = "Curiosidad empática sobre el mundo"
                stage_direction = "(inclina la cabeza con interés genuino)"
                speech_text = (
                    f"Me intriga lo que cuentas sobre {topic}, {listener_name}. "
                    f"Desde la costa siempre llegan noticias cambiantes; cuéntame qué has visto en el valle."
                )

        # 3. Marta (Cronista / Aprendiz en Aethelgard)
        elif speaker_name == "Marta":
            if any(k in topic_clean for k in ["aduana", "deuda", "dinero", "julian", "impuesto"]):
                conversational_intent = "Denuncia crítica y advertencia solidaria"
                stage_direction = "(baja la voz y ajusta su cuaderno de notas)"
                speech_text = (
                    f"No te fíes de las cuentas pulcras de Bahiagris, {listener_name}. "
                    f"He cotejado los aranceles del grano y los números aprietan deliberadamente a los artesanos del valle."
                )
            else:
                conversational_intent = "Indagación analítica de cronista"
                stage_direction = "(toma nota mentalmente con mirada perspicaz)"
                speech_text = (
                    f"Es interesante que menciones {topic}, {listener_name}. "
                    f"Cuando se juntan testimonios de distintos biomas empiezan a verse patrones que nadie cuenta en voz alta."
                )

        # 4. Julian (Tasador y Gerente de Aduanas)
        elif speaker_name == "Julian":
            conversational_intent = "Cálculo arancelario y pragmatismo frío"
            stage_direction = "(revisa su libro de tasas y alza una ceja con impaciencia)"
            speech_text = (
                f"Seamos prácticos, {listener_name}. Si ese asunto de {topic} no afecta a la solvencia de los fletes "
                f"ni al balance de aduanas en Monedas de Plata, no veo razón para demorarnos."
            )

        # 5. Genérico contextual basado en estado PAD y conocimiento
        else:
            if pad.arousal > 0.6 and pad.pleasure < -0.2:
                stage_direction = "(mira con inquietud alrededor, hablando con tono tenso)"
                speech_text = f"No es momento sosegado para tratar sobre {topic}, {listener_name}; el ambiente está demasiado revuelto."
            elif knowledge_node and pad.pleasure >= 0.0:
                stage_direction = "(asiente con serenidad apoyándose en su experiencia de oficio)"
                speech_text = f"Por lo que he comprobado sobre {topic}, {listener_name}: {knowledge_node.insight}"
            elif pad.pleasure > 0.2:
                stage_direction = "(asiente amablemente con tono relajado)"
                speech_text = f"Sobre {topic}, {listener_name}, siempre conviene escucharnos entre vecinos cuando hay un respiro."
            else:
                stage_direction = "(se encoge de hombros con sobriedad cotidiana)"
                speech_text = f"Cada oficio ve {topic} a su manera, {listener_name}; en Aethelgard hay que juzgar por los hechos."

        return {
            "speaker": speaker_name,
            "listener": listener_name,
            "topic": topic,
            "stage_direction": stage_direction,
            "speech_text": speech_text,
            "conversational_intent": conversational_intent,
            "full_dialogue": f"{speaker_name} {stage_direction}: \"{speech_text}\""
        }
