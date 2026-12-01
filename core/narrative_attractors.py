"""
Módulo de Atractores Narrativos y Campos de Potencial (Narrative Potential Fields).
Permite al diseñador del juego o director narrativo emitir fuerzas contextuales
que guían suavemente las decisiones de los NPCs sin violar su libre albedrío aparente.
"""
from dataclasses import dataclass, field
from typing import Dict, List, Any, Optional
import math

@dataclass
class NarrativeAttractor:
    id: str
    title: str
    description: str
    location_name: str
    coordinates: tuple  # (x, y) en metros en el mapa virtual
    radius_m: float
    valence_impact: float  # Alteración emocional potencial
    thematic_tags: List[str]  # e.g., ['comercio', 'rebelion', 'panaderia', 'crimen']
    intensity: float  # Fuerza de atracción 0.0 a 1.0
    active: bool = True

class NarrativeFieldManager:
    """Gestiona los puntos de interés narrativo en la ciudad."""
    def __init__(self):
        self.attractors: Dict[str, NarrativeAttractor] = {}
        self._init_default_attractors()

    def _init_default_attractors(self):
        self.add_attractor(NarrativeAttractor(
            id="attr_feria_oakhaven",
            title="Gran Feria de Artesanos en la Plaza Mayor de Oakhaven",
            description="Caravanas del valle y la costa ofrecen harinas raras, especias y tratados de oficio.",
            location_name="Plaza Mayor de Oakhaven",
            coordinates=(0.0, 0.0),
            radius_m=80.0,
            valence_impact=0.4,
            thematic_tags=["artesania", "harina", "libros", "comercio", "cultura", "pan", "amistad"],
            intensity=0.85
        ))
        self.add_attractor(NarrativeAttractor(
            id="attr_puerta_cantera",
            title="Acordonamiento de la Puerta Rúnica en Peña Gris",
            description="El capitán Varek vigila la cavidad sellada hallada por los canteros en la galería norte.",
            location_name="Cantera de Peña Gris",
            coordinates=(120.0, -50.0),
            radius_m=60.0,
            valence_impact=-0.4,
            thematic_tags=["cantera", "piedra", "guardia", "misterio", "runas", "peligro", "varek"],
            intensity=0.90
        ))
        self.add_attractor(NarrativeAttractor(
            id="attr_asamblea_roble",
            title="Asamblea Gremial en la Taberna El Roble",
            description="Artesanos y jornaleros se reúnen al calor de la chimenea para fijar precios solidarios frente a aduanas.",
            location_name="Taberna El Roble",
            coordinates=(-40.0, 30.0),
            radius_m=50.0,
            valence_impact=0.3,
            thematic_tags=["libertad", "gremio", "solidaridad", "autonomia", "justicia", "posada", "aduanas"],
            intensity=0.75
        ))

    def add_attractor(self, attractor: NarrativeAttractor):
        self.attractors[attractor.id] = attractor

    def evaluate_resonance(self, agent) -> List[Dict[str, Any]]:
        """
        Calcula la resonancia motivacional de cada atractor para un NPC dado.
        La resonancia depende de los valores nucleares, pasiones, anhelos y rol del NPC.
        """
        results = []
        agent_passions = [p.lower() for p in agent.sheet.psyche.passions]
        agent_dreams = [d.lower() for d in agent.sheet.psyche.dreams_and_hopes]
        agent_values = [v.lower() for v in agent.sheet.identity.core_values]
        agent_interests = " ".join(agent_passions + agent_dreams + agent_values + [agent.role.lower(), agent.name.lower()])

        for attr in self.attractors.values():
            if not attr.active:
                continue

            matches = sum(1 for tag in attr.thematic_tags if tag in agent_interests)
            relevance = matches / max(1, len(attr.thematic_tags))
            
            resonance_score = (relevance * 0.55 + attr.intensity * 0.30 + agent.drives.curiosity * 0.15)
            
            if resonance_score > 0.20:
                results.append({
                    "attractor_id": attr.id,
                    "title": attr.title,
                    "location": attr.location_name,
                    "resonance_score": round(resonance_score, 3),
                    "action_suggestion": f"Sentir un impulso intuitivo de acudir a {attr.location_name} motivado por: {attr.title}",
                    "thematic_fit": matches
                })

        results.sort(key=lambda x: x["resonance_score"], reverse=True)
        return results
