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
    location_id: str = "plaza_valle"
    expires_at_tick: Optional[int] = None
    dynamic: bool = False

class NarrativeFieldManager:
    """Gestiona los puntos de interés narrativo (estáticos y dinámicos por eventos del mundo)."""
    def __init__(self, world_server: Optional[Any] = None):
        self.attractors: Dict[str, NarrativeAttractor] = {}
        use_default = True
        if world_server is not None and getattr(world_server, "scenario", None) is not None:
            era_id = getattr(getattr(world_server, "era_package", None), "era_id", "aethelgard_medieval")
            use_default = bool(getattr(world_server.scenario, "use_default_aethelgard_catalog", True)) and era_id == "aethelgard_medieval"
        if use_default:
            self._init_default_attractors()
        else:
            self._init_era_attractors(world_server)

    def _init_era_attractors(self, world_server: Any):
        """Inicializa atractores narrativos propios del escenario y época activos (cero léxico medieval)."""
        era_name = getattr(getattr(world_server, "era_package", None), "name", "la comunidad")
        scen_name = getattr(getattr(world_server, "scenario", None), "name", era_name)
        locs = list(getattr(world_server, "locations", {}).values())
        if not locs:
            return
        pub_loc = next((l for l in locs if getattr(l, "space_type", "") == "public"), locs[0])
        work_loc = next((l for l in locs if l.id != pub_loc.id), pub_loc)
        self.add_attractor(NarrativeAttractor(
            id=f"attr_foro_{pub_loc.id}",
            title=f"Encuentro Cívico y Técnico en {pub_loc.name}",
            description=f"Habitantes e investigadores de {scen_name} intercambian recursos, noticias y proyectos.",
            location_name=pub_loc.name,
            coordinates=(0.0, 0.0),
            radius_m=80.0,
            valence_impact=0.35,
            thematic_tags=["comercio", "ciencia", "cultura", "innovacion", "debate"],
            intensity=0.80,
            location_id=pub_loc.id,
        ))
        if work_loc.id != pub_loc.id:
            self.add_attractor(NarrativeAttractor(
                id=f"attr_taller_{work_loc.id}",
                title=f"Actividad Cooperativa en {work_loc.name}",
                description=f"Especialistas de {era_name} prueban mejoras prácticas y debaten propuestas locales.",
                location_name=work_loc.name,
                coordinates=(60.0, 20.0),
                radius_m=65.0,
                valence_impact=0.25,
                thematic_tags=["tecnologia", "oficio", "gobierno", "recursos"],
                intensity=0.72,
                location_id=work_loc.id,
            ))

    def refresh_for_world(self, world_server: Any):
        """Reconstruye atractores base acordes a la época y escenario cargados."""
        self.attractors.clear()
        era_id = getattr(getattr(world_server, "era_package", None), "era_id", "aethelgard_medieval")
        use_default = bool(getattr(getattr(world_server, "scenario", None), "use_default_aethelgard_catalog", True)) and era_id == "aethelgard_medieval"
        if use_default:
            self._init_default_attractors()
        else:
            self._init_era_attractors(world_server)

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
            intensity=0.85,
            location_id="plaza_valle",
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
            intensity=0.90,
            location_id="cantera_principal",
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
            intensity=0.75,
            location_id="taberna_el_roble",
        ))

    def add_attractor(self, attractor: NarrativeAttractor):
        self.attractors[attractor.id] = attractor

    def spawn_dynamic_attractor(self, attractor_id: str, title: str, description: str,
                                location_id: str = "plaza_valle",
                                location_name: str = "Plaza Mayor del Valle",
                                thematic_tags: Optional[List[str]] = None,
                                valence_impact: float = 0.25,
                                intensity: float = 0.82,
                                expires_at_tick: Optional[int] = None,
                                coordinates: tuple = (0.0, 0.0)) -> NarrativeAttractor:
        """Crea o renueva un atractor narrativo dinámico generado por una ley, carestía o crisis real."""
        attr = NarrativeAttractor(
            id=attractor_id,
            title=title,
            description=description,
            location_name=location_name,
            coordinates=coordinates,
            radius_m=70.0,
            valence_impact=valence_impact,
            thematic_tags=list(thematic_tags or ["comercio", "gremio", "asamblea"]),
            intensity=max(0.2, min(1.0, float(intensity))),
            active=True,
            location_id=location_id,
            expires_at_tick=expires_at_tick,
            dynamic=True,
        )
        self.attractors[attr.id] = attr
        # Limitar el total de atractores dinámicos activos simultáneos para no saturar la resonancia
        dyn = [a for a in self.attractors.values() if a.dynamic]
        if len(dyn) > 10:
            dyn.sort(key=lambda a: (a.expires_at_tick if a.expires_at_tick is not None else 10**9))
            for old in dyn[:-10]:
                self.attractors.pop(old.id, None)
        return attr

    def prune_expired_attractors(self, current_tick: int) -> int:
        """Elimina atractores dinámicos cuya ventana de vigencia haya expirado."""
        expired = [
            aid for aid, a in self.attractors.items()
            if a.dynamic and a.expires_at_tick is not None and current_tick > a.expires_at_tick
        ]
        for aid in expired:
            self.attractors.pop(aid, None)
        return len(expired)

    def list_active_attractors(self) -> List[Dict[str, Any]]:
        return [
            {
                "id": a.id,
                "title": a.title,
                "description": a.description,
                "location_id": a.location_id,
                "location_name": a.location_name,
                "intensity": a.intensity,
                "dynamic": a.dynamic,
                "expires_at_tick": a.expires_at_tick,
                "thematic_tags": list(a.thematic_tags),
            }
            for a in self.attractors.values()
            if a.active
        ]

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
                    "location_id": attr.location_id,
                    "dynamic": attr.dynamic,
                    "resonance_score": round(resonance_score, 3),
                    "action_suggestion": f"Sentir un impulso intuitivo de acudir a {attr.location_name} motivado por: {attr.title}",
                    "thematic_fit": matches
                })

        results.sort(key=lambda x: x["resonance_score"], reverse=True)
        return results
