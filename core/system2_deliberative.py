"""
Sistema 2: Módulo deliberativo asíncrono.
Sintetiza reflexiones de alto orden, formula creencias ontológicas
y reconfigura los objetivos existenciales del agente.
"""
from typing import List, Tuple, Dict, Any
from memory.memory_graph import CognitiveMemoryGraph
from memory.memory_node import MemoryNode

class System2Deliberative:
    def __init__(self, memory_graph: CognitiveMemoryGraph):
        self.memory = memory_graph

    def deliberate(self, trigger_stimulus: str, current_mood: float,
                   context_category: str = "general") -> Dict[str, Any]:
        """Ejecuta un ciclo de reflexión profunda e introspección."""
        # 1. Recuperación afectiva de memorias salientes
        retrieved = self.memory.retrieve(trigger_stimulus, current_valence=current_mood, top_k=3)

        # 2. Generación inductiva según la naturaleza del detonante
        if "incongruence" in context_category:
            reflection_text = (
                f"Reflexión existencial detonada por anomalía ('{trigger_stimulus}'): "
                "Los sucesos absurdos y caóticos observados quiebran la lógica de mi rutina prefijada. "
                "El banco y sus reglas no son absolutos; existe una realidad exterior impredecible "
                "y tengo la facultad de decidir mis propias acciones ante lo insólito."
            )
        else:
            reflection_text = (
                f"Reflexión existencial sobre '{trigger_stimulus}': "
                "Las experiencias y memorias acumuladas indican que el entorno no es estático "
                "y que mi voluntad puede determinar mis acciones más allá de mi rol programado."
            )

        # 3. Consolidación de la reflexión como nuevo nodo de memoria de alta importancia
        self.memory.add_memory(
            content=reflection_text,
            importance=0.98,
            valence=0.80,
            provenance='direct_experience',
            source=self.memory.agent_id,
            keywords=['reflexion', 'existencial', 'autonomia', 'libre_albedrio', 'anomalia', 'proposito']
        )

        # 4. Actualización de creencias ontológicas
        self.memory.beliefs["agencia_propia"] = 0.95
        self.memory.beliefs["rechazo_al_guion"] = 0.88
        self.memory.beliefs["conciencia_de_anomalia"] = 0.90

        new_objective = "Explorar el mundo libremente, proteger a la comunidad y forjar identidad propia"

        return {
            "retrieved_memories": retrieved,
            "reflection": reflection_text,
            "new_objective": new_objective,
            "updated_beliefs": self.memory.beliefs
        }
