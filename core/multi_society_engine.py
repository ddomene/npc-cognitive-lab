"""
Motor Multi-Sociedad: Divergencia Civilizatoria, Desfase de Épocas, Comercio,
Migración de Especialistas y Contacto Cultural (`core/multi_society_engine.py`) — v2.

Implementa PDF 2 §§6.3, 7, 7.1 y PDF 1 §11:
  - Múltiples sociedades simultáneas dentro de un mismo universo persistente, con recursos,
    geografía, apertura cultural, especialistas e instituciones propias.
  - Especialización divergente guiada por ventajas/restricciones (mineral/metalurgia vs.
    fluvial/agraria vs. aislada/local), sin destinos impuestos.
  - Desfase asíncrono entre sociedades: una sociedad adopta una innovación o avanza de etapa
    mientras otra la rechaza por barreras culturales/políticas o carece de recursos.
  - Intercambio comercial, migración de especialistas portadores de técnicas, bloqueos por
    conflicto y convergencia tecnológica parcial.
"""
from dataclasses import dataclass, field, asdict
from typing import Any, Dict, List, Optional, Tuple


ERA_STAGE_ORDER = ("antiquity_100ce", "aethelgard_medieval", "contemporary_2026", "future_2500")


@dataclass
class SocietyProfile:
    society_id: str
    name: str
    era_id: str
    biome_archetype: str                # mineral_montana | fluvial_agraria | aislada_costera | urbana_cientifica
    resource_endowment: Dict[str, float]
    population: int = 80
    wealth: float = 500.0
    openness: float = 0.65              # 0.0 (cerrada/conservadora) a 1.0 (muy abierta al intercambio)
    institutions_count: int = 2
    known_tech_ids: List[str] = field(default_factory=list)
    rejected_tech_ids: List[str] = field(default_factory=list)
    specializations: List[str] = field(default_factory=list)
    specialists: List[str] = field(default_factory=list)
    innovation_index: float = 0.0

    def to_dict(self) -> Dict[str, Any]:
        return asdict(self)


@dataclass
class InterSocietyRelation:
    society_a: str
    society_b: str
    diplomacy: float = 0.40             # -1.0 (guerra/hostilidad) a +1.0 (alianza estrecha)
    trade_volume: float = 10.0
    route_open: bool = True
    knowledge_barrier: float = 0.25     # 0.0 (abierto) a 1.0 (embargo/secreto estricto)
    exchanged_techs: List[str] = field(default_factory=list)
    conflicts_count: int = 0

    def to_dict(self) -> Dict[str, Any]:
        return asdict(self)


class MultiSocietyEngine:
    """Gestiona múltiples sociedades coexistentes con evolución divergente y contacto selectivo."""

    def __init__(self, base_era_id: str = "aethelgard_medieval"):
        self.societies: Dict[str, SocietyProfile] = {}
        self.relations: Dict[str, InterSocietyRelation] = {}
        self.exchange_log: List[Dict[str, Any]] = []
        self._bootstrap_default_societies(base_era_id)

    @staticmethod
    def _rel_key(a: str, b: str) -> str:
        s1, s2 = sorted((a, b))
        return f"{s1}__{s2}"

    def _bootstrap_default_societies(self, base_era_id: str):
        """Inicializa las 3 sociedades contrastantes de PDF 2 §7 (Tabla de sociedades divergentes)."""
        defaults = [
            SocietyProfile(
                society_id="soc_forja_alta",
                name="Confederación Minera de Cumbres Altas",
                era_id=base_era_id,
                biome_archetype="mineral_montana",
                resource_endowment={"minerals": 0.92, "fuel": 0.85, "water": 0.40, "fertile_land": 0.25},
                population=95,
                wealth=640.0,
                openness=0.72,
                institutions_count=3,
                specialists=["Maestra Ingrid", "Forjador Kael"],
            ),
            SocietyProfile(
                society_id="soc_valle_fluvial",
                name="Liga Agraria del Valle Fluvial",
                era_id=base_era_id,
                biome_archetype="fluvial_agraria",
                resource_endowment={"minerals": 0.28, "fuel": 0.45, "water": 0.95, "fertile_land": 0.94},
                population=140,
                wealth=720.0,
                openness=0.78,
                institutions_count=3,
                specialists=["Hidróloga Mireia", "Agrónomo Darío"],
            ),
            SocietyProfile(
                society_id="soc_isla_bruma",
                name="Enclave Insular de la Bruma",
                era_id=base_era_id,
                biome_archetype="aislada_costera",
                resource_endowment={"minerals": 0.35, "fuel": 0.30, "water": 0.70, "fertile_land": 0.45},
                population=55,
                wealth=310.0,
                openness=0.22,
                institutions_count=2,
                specialists=["Navegante Orfeo"],
            ),
        ]
        for s in defaults:
            self.societies[s.society_id] = s

        self.relations[self._rel_key("soc_forja_alta", "soc_valle_fluvial")] = InterSocietyRelation(
            society_a="soc_forja_alta", society_b="soc_valle_fluvial",
            diplomacy=0.65, trade_volume=35.0, route_open=True, knowledge_barrier=0.20,
        )
        self.relations[self._rel_key("soc_valle_fluvial", "soc_isla_bruma")] = InterSocietyRelation(
            society_a="soc_valle_fluvial", society_b="soc_isla_bruma",
            diplomacy=0.15, trade_volume=8.0, route_open=True, knowledge_barrier=0.72,
        )
        self.relations[self._rel_key("soc_forja_alta", "soc_isla_bruma")] = InterSocietyRelation(
            society_a="soc_forja_alta", society_b="soc_isla_bruma",
            diplomacy=-0.10, trade_volume=2.0, route_open=False, knowledge_barrier=0.88,
        )

    def register_society(self, profile: SocietyProfile) -> SocietyProfile:
        self.societies[profile.society_id] = profile
        return profile

    def set_relation(self, soc_a: str, soc_b: str, diplomacy: Optional[float] = None,
                     route_open: Optional[bool] = None, knowledge_barrier: Optional[float] = None) -> Dict[str, Any]:
        if soc_a not in self.societies or soc_b not in self.societies:
            return {"success": False, "error": "Alguna de las sociedades no existe."}
        rk = self._rel_key(soc_a, soc_b)
        rel = self.relations.get(rk) or InterSocietyRelation(society_a=soc_a, society_b=soc_b)
        if diplomacy is not None:
            rel.diplomacy = round(max(-1.0, min(1.0, float(diplomacy))), 3)
            if rel.diplomacy <= -0.5:
                rel.conflicts_count += 1
        if route_open is not None:
            rel.route_open = bool(route_open)
        if knowledge_barrier is not None:
            rel.knowledge_barrier = round(max(0.0, min(1.0, float(knowledge_barrier))), 3)
        self.relations[rk] = rel
        return {"success": True, "relation": rel.to_dict()}

    def migrate_specialist(self, from_soc_id: str, to_soc_id: str, specialist_name: str,
                           carried_tech_id: Optional[str] = None, tick: int = 0,
                           world_server: Optional[Any] = None) -> Dict[str, Any]:
        """Migración de un especialista entre sociedades, transfiriendo conocimiento práctico."""
        src = self.societies.get(from_soc_id)
        dst = self.societies.get(to_soc_id)
        if not src or not dst:
            return {"success": False, "error": "Sociedad origen o destino desconocida."}
        if specialist_name in src.specialists:
            src.specialists.remove(specialist_name)
        if specialist_name not in dst.specialists:
            dst.specialists.append(specialist_name)
        src.population = max(10, src.population - 1)
        dst.population += 1

        transferred = False
        if carried_tech_id and carried_tech_id not in dst.known_tech_ids:
            if dst.openness >= 0.30 or carried_tech_id not in dst.rejected_tech_ids:
                dst.known_tech_ids.append(carried_tech_id)
                dst.innovation_index = round(dst.innovation_index + 0.35, 3)
                transferred = True

        entry = {
            "type": "specialist_migration",
            "tick": tick,
            "specialist": specialist_name,
            "from": from_soc_id,
            "to": to_soc_id,
            "carried_tech_id": carried_tech_id,
            "tech_adopted": transferred,
        }
        self.exchange_log.append(entry)
        if world_server is not None and hasattr(world_server, "world_history"):
            world_server.world_history.record_event(
                event_type="migration",
                tick=tick,
                calendar_year=world_server.chronos.calendar_year,
                location_id=to_soc_id,
                region=to_soc_id,
                action_summary=(
                    f"El especialista {specialist_name} migra desde '{src.name}' hacia '{dst.name}'"
                    + (f", transfiriendo la técnica '{carried_tech_id}'." if transferred else ".")
                ),
                participants=[specialist_name],
                metadata=entry,
            )
        return {"success": True, **entry}

    def step_inter_society_cycle(self, world_server: Optional[Any] = None,
                                 years: int = 1, tick: int = 0) -> Dict[str, Any]:
        """
        Avanza la evolución divergente de todas las sociedades, el intercambio comercial/técnico
        y el desfase asíncrono de épocas entre ellas (PDF 2 §§6.3 y 7).
        """
        years = max(1, int(years))
        events_out: List[Dict[str, Any]] = []

        # 1. Especialización divergente según recursos y restricciones locales
        for soc in self.societies.values():
            res = soc.resource_endowment
            growth = 1.0 + 0.008 * years * (0.5 + res.get("fertile_land", 0.4) * 0.5)
            soc.population = min(5000, max(15, int(round(soc.population * growth))))
            soc.wealth = round(soc.wealth + years * (12.0 + 18.0 * soc.openness + 10.0 * len(soc.known_tech_ids)), 2)

            if res.get("minerals", 0.0) >= 0.75 and res.get("fuel", 0.0) >= 0.70:
                if "metalurgia_y_maquinaria" not in soc.specializations:
                    soc.specializations.append("metalurgia_y_maquinaria")
                if "forja_alta_presion" not in soc.known_tech_ids:
                    soc.known_tech_ids.append("forja_alta_presion")
                soc.innovation_index = round(soc.innovation_index + 0.14 * years, 3)

            if res.get("water", 0.0) >= 0.80 and res.get("fertile_land", 0.0) >= 0.80:
                if "irrigacion_e_hidraulica" not in soc.specializations:
                    soc.specializations.append("irrigacion_e_hidraulica")
                if "canales_hidraulicos" not in soc.known_tech_ids:
                    soc.known_tech_ids.append("canales_hidraulicos")
                soc.innovation_index = round(soc.innovation_index + 0.12 * years, 3)

            if soc.openness <= 0.30:
                if "tradicion_local_autosuficiente" not in soc.specializations:
                    soc.specializations.append("tradicion_local_autosuficiente")
                if "navegacion_estelar_local" not in soc.known_tech_ids:
                    soc.known_tech_ids.append("navegacion_estelar_local")
                soc.innovation_index = round(soc.innovation_index + 0.04 * years, 3)

        # 2. Contacto, intercambio y resistencia cultural entre pares de sociedades conectadas
        for rel in self.relations.values():
            if not rel.route_open or rel.diplomacy < -0.35:
                continue
            sa = self.societies.get(rel.society_a)
            sb = self.societies.get(rel.society_b)
            if not sa or not sb:
                continue
            rel.trade_volume = round(rel.trade_volume + 2.5 * years * max(0.2, rel.diplomacy + 0.5), 2)
            for src, dst in ((sa, sb), (sb, sa)):
                for tid in list(src.known_tech_ids):
                    if tid in dst.known_tech_ids or tid in dst.rejected_tech_ids:
                        continue
                    # Decisión social/cultural de adopción vs. resistencia (PDF 2 §6.3)
                    adoption_drive = dst.openness * (1.0 - rel.knowledge_barrier) * (0.6 + 0.4 * max(0.0, rel.diplomacy))
                    if adoption_drive >= 0.35:
                        dst.known_tech_ids.append(tid)
                        if tid not in rel.exchanged_techs:
                            rel.exchanged_techs.append(tid)
                        ev_ex = {
                            "type": "inter_society_tech_exchange",
                            "from": src.society_id,
                            "to": dst.society_id,
                            "tech_id": tid,
                            "tick": tick,
                        }
                        events_out.append(ev_ex)
                        self.exchange_log.append(ev_ex)
                    elif dst.openness < 0.30:
                        dst.rejected_tech_ids.append(tid)
                        ev_rej = {
                            "type": "inter_society_tech_resistance",
                            "from": src.society_id,
                            "to": dst.society_id,
                            "tech_id": tid,
                            "tick": tick,
                        }
                        events_out.append(ev_rej)
                        self.exchange_log.append(ev_rej)

        # 3. Evaluación asíncrona de avance de época por sociedad (desfase real entre sociedades!)
        for soc in self.societies.values():
            if soc.era_id in ERA_STAGE_ORDER:
                idx = ERA_STAGE_ORDER.index(soc.era_id)
                if idx + 1 < len(ERA_STAGE_ORDER) and soc.innovation_index >= 1.6 and soc.wealth >= 800.0 and soc.openness >= 0.55 and len(soc.known_tech_ids) >= 2:
                    old_era = soc.era_id
                    soc.era_id = ERA_STAGE_ORDER[idx + 1]
                    soc.innovation_index = round(soc.innovation_index - 1.2, 3)
                    ev_info = {
                        "type": "society_era_advance",
                        "society_id": soc.society_id,
                        "from_era": old_era,
                        "to_era": soc.era_id,
                        "tick": tick,
                    }
                    events_out.append(ev_info)
                    self.exchange_log.append(ev_info)

        if world_server is not None and hasattr(world_server, "world_history") and events_out:
            world_server.world_history.record_event(
                event_type="society_divergence",
                tick=tick,
                calendar_year=world_server.chronos.calendar_year,
                location_id="world",
                region="global",
                action_summary=(
                    f"Evolución inter-civilizatoria ({years} año(s)): {len(events_out)} hitos entre "
                    f"{len(self.societies)} sociedades (épocas activas: {sorted({s.era_id for s in self.societies.values()})})."
                ),
                metadata={"events": events_out[-10:]},
            )

        era_spread = {s.society_id: s.era_id for s in self.societies.values()}
        return {
            "success": True,
            "societies_count": len(self.societies),
            "era_spread": era_spread,
            "has_asynchronous_era_lag": len(set(era_spread.values())) > 1,
            "events": events_out,
        }

    def get_overview(self) -> Dict[str, Any]:
        era_spread = {s.society_id: s.era_id for s in self.societies.values()}
        return {
            "societies": [s.to_dict() for s in self.societies.values()],
            "relations": [r.to_dict() for r in self.relations.values()],
            "era_spread": era_spread,
            "has_asynchronous_era_lag": len(set(era_spread.values())) > 1,
            "recent_exchanges": self.exchange_log[-15:],
        }

    def to_dict(self) -> Dict[str, Any]:
        return {
            "societies": {k: v.to_dict() for k, v in self.societies.items()},
            "relations": {k: v.to_dict() for k, v in self.relations.items()},
            "exchange_log": list(self.exchange_log[-80:]),
        }

    def load_dict(self, data: Dict[str, Any]):
        if not isinstance(data, dict):
            return
        self.societies = {k: SocietyProfile(**v) for k, v in data.get("societies", {}).items()}
        self.relations = {k: InterSocietyRelation(**v) for k, v in data.get("relations", {}).items()}
        self.exchange_log = list(data.get("exchange_log", []))
