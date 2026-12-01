"""
Motor de Diálogo Pragmático y Expresivo (DialogueEngine).
Erradica el 'lore dumping' enciclopédico transformando los conocimientos en habla
coloquial viva, modulada por el modelo PAD, la relación social y los valores personales.
"""
from typing import Dict, Any, Optional
from core.character_sheet import CharacterSheet, KnowledgeNode

class DialogueEngine:
    """Generador pragmático de diálogo situacional y natural."""

    @staticmethod
    def formulate_utterance(speaker_sheet: CharacterSheet,
                            listener_sheet: CharacterSheet,
                            topic: str,
                            knowledge_node: Optional[KnowledgeNode] = None) -> Dict[str, Any]:
        """
        Produce una réplica orgánica basada en:
        1. Estado afectivo PAD (Placer, Arousal, Dominancia)
        2. Relación y confianza epistémica hacia el oyente
        3. Rol, temperamento y pasiones/aversiones del hablante
        4. Conocimiento de fondo (filtrado sin recitar datos puros)
        """
        speaker_name = speaker_sheet.identity.name
        listener_name = listener_sheet.identity.name
        pad = speaker_sheet.emotions.current_pad
        dossier = speaker_sheet.get_social_dossier(listener_name)

        topic_clean = topic.lower().strip()
        insight_core = knowledge_node.insight if knowledge_node else ""

        # Determinar intención pragmática del acto de habla
        stage_direction = ""
        speech_text = ""
        conversational_intent = ""

        # 1. Caso especial: Bruno hablando de Panadería / Masa Madre
        if speaker_name == "Bruno" and any(k in topic_clean for k in ["pan", "masa madre", "ferment", "harina", "horno"]):
            if pad.arousal > 0.65 and pad.pleasure < 0.0:
                # Estresado / Agobiado por el calor del horno
                conversational_intent = "Despachar con urgencia y desahogarse del calor"
                stage_direction = "(se pasa el dorso del antebrazo sudoroso por la frente mientras mira de reojo la pala del horno)"
                speech_text = (f"¡Por favor, {listener_name}, no me vengas con preguntas de harina ahora! "
                               f"Con esta humedad que ha entrado, la masa parece chicle y tengo tres hornadas a punto de pasarse. "
                               f"Déjame sacar esto antes de que se me eche a perder el trabajo de toda la madrugada.")
            elif dossier.epistemic_trust < 0.4 or "banquero" in listener_sheet.current_role.lower():
                # Desconfiado ante Julian o perfiles corporativos
                conversational_intent = "Marcar distancia de clase y defender la dignidad artesanal"
                stage_direction = "(frunce el ceño, cruzándose de brazos cubiertos de harina blanca)"
                speech_text = (f"Mire, {listener_name}... sé cómo piensan ustedes los de corbata. Quieren recetas rápidas, "
                               f"reducir costes y meter levaduras químicas para doblar producción en dos horas. "
                               f"Mi cultivo de masa madre lleva vivo quince años en este sótano; no es algo que se pueda comprar en una franquicia.")
            elif pad.pleasure > 0.3:
                # Orgulloso / Conectando amigablemente (con Guy o Marta)
                conversational_intent = "Transmitir pasión vital y filosofía artesanal informal"
                stage_direction = "(esboza una sonrisa paternal, sacudiéndose las manos sobre el delantal)"
                speech_text = (f"Ah, muchacho... eso que preguntas no es un truco de cocina, es paciencia pura. "
                               f"La masa madre está viva: tienes que dejarla reposar todo un día sin meterle prisas. "
                               f"Como la vida misma, ¿sabes? Si intentas apurarla a la fuerza, solo te queda un ladrillo incomible.")
            else:
                conversational_intent = "Compartir criterio profesional con tono reposado"
                stage_direction = "(comprueba con el dedo la elasticidad de una hogaza recién boleada)"
                speech_text = (f"Verás, {listener_name}, el secreto no es ningún misterio. Es darle sus veinticuatro horas a temperatura fresca "
                               f"para que el grano suelte su aroma natural. Quien te diga que se puede hacer buen pan en media hora, te está mintiendo.")

        # 2. Caso especial: Guy (Cajero Bancario)
        elif speaker_name == "Guy":
            if not speaker_sheet.emotions.current_pad.dominance > 0.2:
                # Guy pasivo/rutinario inicial
                if "banco" in topic_clean or "rutina" in topic_clean or "caja" in topic_clean:
                    conversational_intent = "Conformismo amable con ligera nostalgia"
                    stage_direction = "(acomoda su corbata con una sonrisa cordial algo mecánica)"
                    speech_text = (f"Bueno, ya sabes cómo es Free City Bank, {listener_name}. Cuadramos las cuentas, "
                                   f"atendemos las ventanillas y deseamos a todos que tengan un gran día. Aunque a veces... "
                                   f"uno se pregunta si no habrá algo más allá de este mostrador.")
                else:
                    conversational_intent = "Curiosidad ingenua y apertura empática"
                    stage_direction = "(abre los ojos con interés genuino, apoyándose sobre el mostrador)"
                    speech_text = (f"¿En serio me dices eso sobre {topic}? En el banco nunca escuchamos nada parecido. "
                                   f"Cuéntame más, me encanta escuchar cómo es la vida fuera de estas cuatro paredes.")
            else:
                # Guy despierto/autónomo (libre albedrío activado)
                conversational_intent = "Asertividad consciente, empatía activa e inspiración"
                stage_direction = "(mira fijamente con seguridad, colocándose sus gafas de sol con calma)"
                speech_text = (f"Ya no tengo que seguir el guion fijado, {listener_name}. Durante años pensé que solo era un cajero más. "
                               f"Ahora sé que lo que hagamos con {topic} depende enteramente de nosotros, no de lo que alguien programó.")

        # 3. Caso especial: Marta (En paro / Crítica social)
        elif speaker_name == "Marta":
            if "banco" in topic_clean or "dinero" in topic_clean or "corrupcion" in topic_clean:
                conversational_intent = "Denuncia vehemente y advertencia fraternal"
                stage_direction = "(baja la voz y mira hacia ambos lados antes de inclinarse hacia adelante)"
                speech_text = (f"No te dejes engañar por los folletos brillantes de la gerencia, {listener_name}. "
                               f"Estuve cinco años cuadrando esos balances; los números no cuadran y desvían capital a sus espaldas. "
                               f"Algún día la gente va a abrir los ojos.")
            elif "pan" in topic_clean or "oficio" in topic_clean or "aprender" in topic_clean:
                conversational_intent = "Entusiasmo humilde de aprendiz"
                stage_direction = "(sonríe con ilusión modesta, mostrando restos de harina en los nudillos)"
                speech_text = (f"Estoy empezando con Bruno desde abajo, pero al menos esto es real. Amasas con tus propias manos, "
                               f"cuidas el fermento y ves alimentar a los vecinos. Mil veces mejor que contar billetes ajenos en una jaula.")
            else:
                conversational_intent = "Análisis inquisitivo y cuestionamiento de causas raíz"
                stage_direction = "(se cruza de brazos y asiente pensativa)"
                speech_text = (f"Es curioso que menciones {topic}. La mayoría lo da por sentado, pero si te fijas bien, "
                               f"hay un patrón detrás que nadie se atreve a discutir.")

        # 4. Caso especial: Julian (Banquero Inversionista Gerente)
        elif speaker_name == "Julian":
            conversational_intent = "Condescendencia pragmática y cálculo de rentabilidad"
            stage_direction = "(revisa la hora en su reloj de oro mientras enarca una ceja con impaciencia)"
            speech_text = (f"Seamos prácticos, {listener_name}. El tiempo es capital activo. Si ese asunto de {topic} "
                           f"no incrementa el margen de beneficio o la solvencia de la plaza, francamente no veo por qué debería ocuparme.")

        # 5. Generador Dinámico Genérico Contextual
        else:
            if pad.arousal > 0.6 and pad.pleasure < -0.2:
                # Tensión / Alarma
                stage_direction = "(mira inquieto alrededor, hablando entrecortadamente)"
                speech_text = f"No es el mejor momento para hablar de {topic}, {listener_name}... Las cosas están demasiado tensas por aquí."
            elif pad.pleasure > 0.2:
                # Afable
                stage_direction = "(asiente amablemente con tono relajado)"
                speech_text = f"Respecto a {topic}, {listener_name}... creo que hay mucho de qué hablar si tenemos un momento de calma."
            else:
                # Neutro rutinario
                stage_direction = "(se encoge de hombros con actitud casual)"
                speech_text = f"Bueno, cada quien tiene su punto de vista sobre {topic}. En mi trabajo suelo verlo a diario."

        return {
            "speaker": speaker_name,
            "listener": listener_name,
            "topic": topic,
            "stage_direction": stage_direction,
            "speech_text": speech_text,
            "conversational_intent": conversational_intent,
            "full_dialogue": f"{speaker_name} {stage_direction}: \"{speech_text}\""
        }
