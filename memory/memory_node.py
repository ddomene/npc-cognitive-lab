"""
Estructura de datos para los nodos de memoria episódica, afectiva y reflexiva.
"""
import time
from dataclasses import dataclass
from typing import List, Optional

@dataclass
class MemoryNode:
    id: int
    content: str
    timestamp: float
    importance: float          # 0.0 a 1.0
    emotional_valence: float   # -1.0 (miedo/rechazo) a +1.0 (euforia/afinidad)
    provenance_type: str      # 'direct_experience' o 'social_transmission'
    source_agent: str         # 'self' o ID de otro agente (p. ej. 'Buddy')
    confidence: float         # 1.0 vivencia propia, <0.7 rumor/terceros
    keywords: List[str]

    def __repr__(self) -> str:
        return f"<Mem#{self.id} [{self.provenance_type[:3]}|conf={self.confidence:.2f}|val={self.emotional_valence:+.2f}] {self.content[:40]}...>"
