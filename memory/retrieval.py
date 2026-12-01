"""
Función matemática pentafactorial de recuperación de memoria.
Modula la saliencia según actualidad, importancia, similitud semántica,
congruencia afectiva y certeza de procedencia.
"""
import math
import time
from typing import List, Tuple
from memory.memory_node import MemoryNode
import config

def affective_retrieve(memories: List[MemoryNode], query: str, current_valence: float, top_k: int = 3) -> List[Tuple[MemoryNode, float]]:
    if not memories:
        return []

    query_words = set(query.lower().split())
    scored: List[Tuple[MemoryNode, float]] = []
    now = time.time()

    for mem in memories:
        # 1. Recencia exponencial
        delta_t = max(0.0, now - mem.timestamp)
        recency_score = math.exp(-config.RECENCY_DECAY_LAMBDA * delta_t)

        # 2. Importancia intrínseca
        importance_score = mem.importance

        # 3. Relevancia semántica (Jaccard sobre bolsa de palabras clave)
        mem_words = set(mem.keywords)
        inter = query_words.intersection(mem_words)
        union = query_words.union(mem_words)
        relevance_score = (len(inter) / len(union)) if union else 0.0

        # 4. Congruencia afectiva (cercanía de valencia emocional)
        emotional_distance = abs(current_valence - mem.emotional_valence)
        congruence_score = 1.0 - (emotional_distance / 2.0)

        # 5. Confianza por procedencia epistémica
        confidence_score = mem.confidence

        total_score = (
            config.ALPHA_RECENCY * recency_score +
            config.BETA_IMPORTANCE * importance_score +
            config.GAMMA_RELEVANCE * relevance_score +
            config.DELTA_CONGRUENCE * congruence_score +
            config.EPSILON_CONFIDENCE * confidence_score
        )
        scored.append((mem, total_score))

    scored.sort(key=lambda x: x[1], reverse=True)
    return scored[:top_k]
