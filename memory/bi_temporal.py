"""
Módulo de Memoria Bi-Temporal y Grafo de Conocimiento Temporal (core/bi_temporal.py).
Inspirado en Graphiti (Zep), SuperLocalMemory 4.0 y la taxonomía de memoria persistente:
- Distingue dos líneas de tiempo: Tiempo de Evento (en el mundo simulado) y Tiempo de Aserción (cuándo el NPC lo aprendió).
- Invalidation / Supersession no destructiva: cuando un hecho contradice o actualiza a otro previo,
  el hecho antiguo no se borra, sino que se marca como histórico (superseded_by), manteniendo trazabilidad y auditoría.
- Soporta consultas 'as_of(tick)': permite responder tanto "¿qué es verdad ahora?" como "¿qué creía el NPC en el tick X?".
"""
from dataclasses import dataclass, field, asdict
from typing import Dict, List, Any, Optional, Tuple
import hashlib
import time

@dataclass
class TemporalFact:
    """Hecho o aserción fáctica con metadatos bi-temporales."""
    id: str
    subject: str                  # Entidad sujeto (ej. "Bruno", "Cerveza de Nessa", "Paso del Glaciar")
    predicate: str                # Relación o propiedad (ej. "debe_dinero_a", "precio_actual", "estado_transito")
    object_value: str             # Valor o entidad destino (ej. "200 Monedas de Plata a Julian", "2 Monedas de Plata", "cortado_por_nieve")
    confidence: float = 0.90      # Certeza epistémica (0.0 a 1.0)
    event_tick: int = 0           # Cuándo ocurrió el hecho en el calendario de Aethelgard
    asserted_tick: int = 0        # Cuándo lo aprendió o registró el NPC
    valid_until_tick: Optional[int] = None # Tick en que dejó de ser válido (None = sigue vigente)
    superseded_by_id: Optional[str] = None # ID del nuevo hecho que lo actualizó
    is_current: bool = True       # Si representa la verdad actual para el agente
    source_type: str = "direct_observation" # 'direct_observation', 'social_transmission', 'deduction', 'literature'
    source_agent: str = "self"    # Quién se lo comunicó o de dónde procede
    tags: List[str] = field(default_factory=list)

    def summary(self) -> str:
        status = "ACTUAL" if self.is_current else f"HISTÓRICO (Hasta T-{self.valid_until_tick})"
        return f"[{status}] {self.subject} -> {self.predicate}: '{self.object_value}' (Certeza: {int(self.confidence*100)}% | T-{self.event_tick})"


class BiTemporalMemoryStore:
    """
    Almacén de hechos bi-temporales con resolución no destructiva de contradicciones
    y recuperación calibrada en el tiempo (point-in-time recall).
    """
    def __init__(self, owner_name: str):
        self.owner_name = owner_name
        self.facts: Dict[str, TemporalFact] = {}
        self._counter = 0

    def assert_fact(self, subject: str, predicate: str, object_value: str,
                    tick: int, source_type: str = "direct_observation",
                    source_agent: str = "self", confidence: float = 0.90,
                    tags: Optional[List[str]] = None) -> TemporalFact:
        """
        Registra una nueva aserción bi-temporal. Si existe un hecho vigente con el mismo
        sujeto y predicado pero diferente valor, aplica supersesión temporal no destructiva.
        """
        self._counter += 1
        owner_hash = hashlib.md5(self.owner_name.lower().encode("utf-8")).hexdigest()[:6]
        fact_id = f"fact_{owner_hash}_{self._counter:04d}"
        clean_subj = subject.strip()
        clean_pred = predicate.strip().lower()
        clean_obj = object_value.strip()

        # 1. Detectar conflicto o actualización con hechos vigentes
        for prev_id, prev_fact in list(self.facts.items()):
            if prev_fact.is_current and prev_fact.subject.lower() == clean_subj.lower() and prev_fact.predicate.lower() == clean_pred:
                if prev_fact.object_value != clean_obj:
                    # Invalidation temporal: el hecho anterior se marca como superado
                    prev_fact.is_current = False
                    prev_fact.valid_until_tick = tick
                    prev_fact.superseded_by_id = fact_id
                else:
                    # Es el mismo hecho: reforzar confianza y recencia sin duplicar
                    prev_fact.confidence = min(1.0, prev_fact.confidence + 0.05)
                    prev_fact.event_tick = max(prev_fact.event_tick, tick)
                    return prev_fact

        # 2. Crear y almacenar nuevo hecho vigente
        all_tags = set(tags or [])
        all_tags.add(clean_subj.lower())
        all_tags.add(clean_pred)

        new_fact = TemporalFact(
            id=fact_id,
            subject=clean_subj,
            predicate=clean_pred,
            object_value=clean_obj,
            confidence=confidence,
            event_tick=tick,
            asserted_tick=tick,
            valid_until_tick=None,
            superseded_by_id=None,
            is_current=True,
            source_type=source_type,
            source_agent=source_agent,
            tags=list(all_tags)
        )
        self.facts[fact_id] = new_fact
        return new_fact

    def query_current_facts(self, subject: Optional[str] = None, predicate: Optional[str] = None) -> List[TemporalFact]:
        """Recupera únicamente los hechos que son verdaderos en el presente simulado."""
        results = [f for f in self.facts.values() if f.is_current]
        if subject:
            s_low = subject.lower()
            results = [f for f in results if s_low in f.subject.lower()]
        if predicate:
            p_low = predicate.lower()
            results = [f for f in results if p_low in f.predicate.lower()]
        return sorted(results, key=lambda x: x.event_tick, reverse=True)

    def query_as_of(self, as_of_tick: int, subject: Optional[str] = None) -> List[TemporalFact]:
        """
        Recupera los hechos que eran válidos en un instante histórico exacto 'as_of_tick'.
        Implementa semantics bi-temporales semi-abiertas:
        event_tick <= as_of_tick < valid_until_tick (si expiró).
        """
        valid_facts = []
        for f in self.facts.values():
            if f.event_tick <= as_of_tick:
                if f.valid_until_tick is None or f.valid_until_tick > as_of_tick:
                    valid_facts.append(f)

        if subject:
            s_low = subject.lower()
            valid_facts = [f for f in valid_facts if s_low in f.subject.lower()]
        return sorted(valid_facts, key=lambda x: x.event_tick, reverse=True)

    def get_evolution_timeline(self, subject: str, predicate: str) -> List[Dict[str, Any]]:
        """Devuelve el historial evolutivo completo de un hecho o relación (audit trail)."""
        s_low = subject.lower()
        p_low = predicate.lower()
        matched = [f for f in self.facts.values() if f.subject.lower() == s_low and f.predicate.lower() == p_low]
        matched.sort(key=lambda x: x.asserted_tick)
        return [asdict(f) for f in matched]

    def to_dict(self) -> Dict[str, Any]:
        return {
            "owner_name": self.owner_name,
            "total_facts": len(self.facts),
            "current_facts_count": len([f for f in self.facts.values() if f.is_current]),
            "historical_facts_count": len([f for f in self.facts.values() if not f.is_current]),
            "facts": [asdict(f) for f in self.facts.values()]
        }
