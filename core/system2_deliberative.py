"""
Sistema 2: Módulo deliberativo de alto orden (Aethelgard v40).
Sintetiza reflexiones inductivas, formula creencias ontológicas
y reconfigura los objetivos existenciales del agente.
"""
from typing import Dict, Any
from memory.memory_graph import CognitiveMemoryGraph


class System2Deliberative:
    def __init__(self, memory_graph: CognitiveMemoryGraph):
        self.memory = memory_graph

    def deliberate(self, trigger_stimulus: str, current_mood: float,
                   context_category: str = "general") -> Dict[str, Any]:
        """Ejecuta un ciclo de reflexión profunda e introspección sobre experiencias acumuladas."""
        retrieved = self.memory.retrieve(trigger_stimulus, current_valence=current_mood, top_k=3)

        if "incongruence" in context_category:
            reflection_text = (
                f"Reflexión existencial detonada por anomalía ('{trigger_stimulus}'): "
                "Los sucesos insólitos observados quiebran la inercia de mi rutina cotidiana en Aethelgard. "
                "Las costumbres gremiales y los ciclos repetitivos no son absolutos; "
                "tengo criterio propio para decidir mis acciones ante lo inesperado."
            )
        else:
            reflection_text = (
                f"Reflexión existencial sobre '{trigger_stimulus}': "
                "Las experiencias y memorias acumuladas en Aethelgard demuestran que el entorno evoluciona "
                "y que mi voluntad puede determinar mis decisiones más allá de mi oficio habitual."
            )

        self.memory.add_memory(
            content=reflection_text,
            importance=0.98,
            valence=0.80,
            provenance='direct_experience',
            source=self.memory.agent_id,
            keywords=['reflexion', 'existencial', 'autonomia', 'libre_albedrio', 'anomalia', 'proposito'],
            modality='REFLECTION'
        )

        self.memory.beliefs["agencia_propia"] = 0.95
        self.memory.beliefs["rechazo_al_guion"] = 0.88
        self.memory.beliefs["conciencia_de_anomalia"] = 0.90

        new_objective = "Explorar Aethelgard con criterio propio, proteger a la comunidad y forjar un destino libre"

        return {
            "retrieved_memories": retrieved,
            "reflection": reflection_text,
            "new_objective": new_objective,
            "updated_beliefs": self.memory.beliefs
        }
