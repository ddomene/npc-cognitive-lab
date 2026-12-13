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
    scenario_id: Optional[str] = None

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
                scenario_id="soc_forja_alta",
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
                scenario_id="soc_valle_fluvial",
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
                scenario_id="soc_isla_bruma",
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

        # 3b. Impacto comercial real en el mercado local: las sociedades con ruta abierta suministran su bien especializado
        if world_server is not None and getattr(world_server, "city_market", None) is not None:
            self._inject_inter_society_imports(world_server, years=years)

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

    _SPECIALTY_EXPORTS: Dict[str, Tuple[str, str, float]] = {
        "mineral_montana": ("imp_forja_alta", "Lingote Templado de Cumbres Altas", 24.0),
        "fluvial_agraria": ("imp_riego_fluvial", "Compuerta y Grano Selecto del Valle", 16.0),
        "aislada_costera": ("imp_astrolabio_bruma", "Cartografía y Conservas de la Bruma", 28.0),
        "urbana_cientifica": ("imp_modulo_prec", "Componente de Precisión Interregional", 34.0),
    }

    def _inject_inter_society_imports(self, world_server: Any, years: int = 1) -> List[str]:
        """Inyecta bienes importados de sociedades vecinas abiertas en `CityResourceMarket`."""
        market = getattr(world_server, "city_market", None)
        if market is None or not hasattr(market, "register_artisan_product"):
            return []
        added: List[str] = []
        for soc in self.societies.values():
            if soc.openness < 0.35:
                continue
            cid, cname, price = self._SPECIALTY_EXPORTS.get(
                soc.biome_archetype,
                (f"imp_{soc.society_id}", f"Manufactura de {soc.name}", 20.0),
            )
            qty = min(6.0, max(1.0, float(years) * 0.6))
            market.register_artisan_product(
                comm_id=cid,
                name=cname,
                base_price=price,
                initial_stock=qty,
                producer_npc=soc.name,
                category="comercio_externo",
                origin_book=f"comercio_sociedad:{soc.society_id}",
            )
            added.append(cid)
        return added

    def execute_inter_society_trade(self, world_server: Any, society_id: str,
                                    action: str = "import_specialty",
                                    tech_id: Optional[str] = None,
                                    tick: int = 0) -> Dict[str, Any]:
        """
        Comercio y diplomacia tecnológica viva entre la comunidad local y una sociedad vecina (v2 Bloque 8):
          - `import_specialty`: importa el bien de especialidad de `society_id` a `CityResourceMarket`.
          - `export_tech`: exporta una tecnología emergente local validada, generando regalías en tesorería
            o encontrando resistencia cultural/embargo según apertura de la sociedad destino.
          - `toggle_embargo`: activa o levanta embargo tecnológico/comercial sobre `society_id`.
        """
        soc = self.societies.get(society_id)
        if not soc:
            return {"success": False, "error": f"Sociedad '{society_id}' no encontrada."}
        act = (action or "import_specialty").strip().lower()
        wh = getattr(world_server, "world_history", None)
        cal_year = world_server.chronos.calendar_year if world_server is not None else 0

        if act == "toggle_embargo":
            rel_updated = []
            for rel in self.relations.values():
                if society_id in (rel.society_a, rel.society_b):
                    rel.route_open = not rel.route_open
                    rel.knowledge_barrier = 0.95 if not rel.route_open else 0.25
                    rel_updated.append(rel.to_dict())
            embargoed = any(not r["route_open"] for r in rel_updated) if rel_updated else False
            entry = {"type": "society_embargo", "society_id": society_id, "embargoed": embargoed, "tick": tick}
            self.exchange_log.append(entry)
            if wh is not None:
                wh.record_event(
                    event_type="political_decision",
                    tick=tick,
                    calendar_year=cal_year,
                    location_id=society_id,
                    region=society_id,
                    action_summary=(
                        f"Se {'impone embargo comercial y tecnológico' if embargoed else 'levanta el embargo y reabre ruta'} "
                        f"con '{soc.name}'."
                    ),
                    metadata=entry,
                )
            return {"success": True, **entry, "relations_updated": len(rel_updated)}

        if act == "export_tech":
            sci = getattr(world_server, "science", None)
            if sci is None or not sci.technologies:
                return {"success": False, "error": "No existen tecnologías locales validadas para exportar."}
            rec = sci.technologies.get(tech_id) if tech_id else next(
                (t for t in reversed(list(sci.technologies.values())) if t.maturity in ("validated", "reproducible", "industrializable", "diffused")),
                None,
            )
            if rec is None:
                return {"success": False, "error": "Tecnología especificada no encontrada o no validada."}
            blocked = any(
                society_id in (r.society_a, r.society_b) and (not r.route_open or r.knowledge_barrier >= 0.90)
                for r in self.relations.values()
            )
            if blocked or soc.openness < 0.28:
                if rec.tech_id not in soc.rejected_tech_ids:
                    soc.rejected_tech_ids.append(rec.tech_id)
                entry = {
                    "type": "tech_export_rejected",
                    "society_id": society_id,
                    "tech_id": rec.tech_id,
                    "tech_name": rec.name,
                    "tick": tick,
                }
                self.exchange_log.append(entry)
                if wh is not None:
                    wh.record_event(
                        event_type="society_divergence",
                        tick=tick,
                        calendar_year=cal_year,
                        location_id=society_id,
                        region=society_id,
                        action_summary=f"'{soc.name}' rechaza la importación de '{rec.name}' por barreras culturales o embargo.",
                        metadata=entry,
                    )
                return {"success": True, "accepted": False, **entry}

            if rec.tech_id not in soc.known_tech_ids:
                soc.known_tech_ids.append(rec.tech_id)
            soc.innovation_index = round(soc.innovation_index + 0.30, 3)
            royalty = round(max(12.0, float(rec.manufacturing.get("cost", 15.0)) * 1.6), 2)
            soc.wealth = max(0.0, round(soc.wealth - royalty * 0.5, 2))
            if hasattr(world_server, "governance"):
                world_server.governance.treasury_silver = round(world_server.governance.treasury_silver + royalty, 2)
            entry = {
                "type": "tech_export_accepted",
                "society_id": society_id,
                "society_name": soc.name,
                "tech_id": rec.tech_id,
                "tech_name": rec.name,
                "royalty_received": royalty,
                "tick": tick,
            }
            self.exchange_log.append(entry)
            if wh is not None:
                wh.record_event(
                    event_type="knowledge_transmission",
                    tick=tick,
                    calendar_year=cal_year,
                    location_id=society_id,
                    region=society_id,
                    action_summary=(
                        f"Acuerdo tecnológico inter-civilizatorio: '{soc.name}' adopta '{rec.name}' "
                        f"aportando {royalty:.2f} a la tesorería local."
                    ),
                    participants=[rec.inventor_npc],
                    metadata=entry,
                )
            return {"success": True, "accepted": True, **entry}

        market = getattr(world_server, "city_market", None)
        if market is None:
            return {"success": False, "error": "El mercado local (city_market) no está inicializado."}
        cid, cname, price = self._SPECIALTY_EXPORTS.get(
            soc.biome_archetype,
            (f"imp_{soc.society_id}", f"Manufactura de {soc.name}", 20.0),
        )
        comm = market.register_artisan_product(
            comm_id=cid,
            name=cname,
            base_price=price,
            initial_stock=4.0,
            producer_npc=soc.name,
            category="comercio_externo",
            origin_book=f"comercio_sociedad:{soc.society_id}",
        )
        soc.wealth = round(soc.wealth + price * 2.0, 2)
        entry = {
            "type": "inter_society_import",
            "society_id": society_id,
            "society_name": soc.name,
            "commodity_id": comm.id,
            "commodity_name": comm.name,
            "stock_after": comm.total_stock,
            "unit_price": comm.current_price,
            "tick": tick,
        }
        self.exchange_log.append(entry)
        if wh is not None:
            wh.record_event(
                event_type="society_divergence",
                tick=tick,
                calendar_year=cal_year,
                location_id=society_id,
                region=society_id,
                action_summary=f"Caravana comercial de '{soc.name}' entrega lote de '{comm.name}' al mercado local.",
                metadata=entry,
            )
        return {"success": True, **entry}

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
