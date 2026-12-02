"""
Grafo y almacén central de memorias del agente (vanguard memory integrated).
"""
import time
from typing import List, Dict, Optional, Tuple, Any
from memory.memory_node import MemoryNode
from memory.retrieval import affective_retrieve
from memory.cognitive_cortex import VanguardCognitiveCortex
import config

class CognitiveMemoryGraph:
    def __init__(self, agent_id: str, role: str = "Habitante", persona_desc: str = ""):
        self.agent_id = agent_id
        self.role = role
        self.memories: List[MemoryNode] = []
        self.beliefs: Dict[str, float] = {}
        self.node_counter = 0

        # Córtex Cognitivo de Vanguardia (6 Modalidades, Bi-Temporal, Letta Core Blocks, RRF)
        self.cortex = VanguardCognitiveCortex(
            agent_name=agent_id,
            role=role,
            persona_desc=persona_desc,
            player_name="Aventurero"
        )

    def add_memory(self, content: str, importance: float, valence: float,
                   provenance: str = 'direct_experience', source: str = 'self',
                   keywords: Optional[List[str]] = None, tick: int = 0,
                   modality: str = "EVENT", entities: Optional[List[str]] = None,
                   metadata: Optional[Dict[str, Any]] = None) -> MemoryNode:
        self.node_counter += 1
        conf = config.CONFIDENCE_DIRECT_EXPERIENCE if provenance == 'direct_experience' else config.CONFIDENCE_SOCIAL_TRANSMISSION
        kw = keywords if keywords else [w.lower().strip(".,;:?!\"'") for w in content.split() if len(w) > 3]

        mem = MemoryNode(
            id=self.node_counter,
            content=content,
            timestamp=time.time(),
            importance=max(0.0, min(1.0, importance)),
            emotional_valence=max(-1.0, min(1.0, valence)),
            provenance_type=provenance,
            source_agent=source,
            confidence=conf,
            keywords=kw
        )
        self.memories.append(mem)
        if len(self.memories) > 250:
            self.memories = self.memories[-250:]

        # Ingestar simultáneamente en el córtex cognitivo de vanguardia
        self.cortex.record_memory(
            modality=modality,
            content=content,
            tick=tick,
            importance=importance,
            valence=valence,
            confidence=conf,
            provenance=provenance,
            source_agent=source,
            entities=entities or [source, self.agent_id],
            keywords=kw,
            metadata=metadata
        )

        return mem

    def retrieve(self, query: str, current_valence: float, top_k: int = 3) -> List[Tuple[MemoryNode, float]]:
        """Recuperación afectiva clásica (backward-compatible)."""
        return affective_retrieve(self.memories, query, current_valence, top_k=top_k)

    def retrieve_hybrid(self, query: str, current_tick: int, current_valence: float = 0.0,
                        modal_filter: Optional[List[str]] = None, top_k: int = 5):
        """Recuperación de vanguardia multi-señal con Fusión Reciprocal Rank (RRF)."""
        return self.cortex.retrieve_hybrid_context(
            query=query,
            current_tick=current_tick,
            current_valence=current_valence,
            modal_filter=modal_filter,
            top_k=top_k
        )

    def count(self) -> int:
        return len(self.memories)
