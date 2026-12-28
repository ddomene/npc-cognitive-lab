"""
Motor de Salud/Curandería y Orden/Justicia de Aethelgard (core/health_justice_engine.py — Fase 8).

Cierra el bucle causal de los dos últimos roles especializados del mapa:
1. Boticarias / Curanderas (`Elena`, `Marta` y roles afines):
   - Condiciones de salud reales derivadas de temporal severo, agotamiento crónico o brotes leves
     (`fiebre_estacional`, `agotamiento_temporal`, `catarro_humedo`).
   - Los NPCs enfermos pierden energía más rápido y buscan atención; las curanderas los tratan
     con remedios herbales, cobran tarifa justa (0 MP a familiares o insolventes), mejoran vínculos
     sociales y asientan el historial en memoria episódica/bi-temporal.
2. Guardia Comarcal (`Belisario`, `Selene`, `Roderick`, `Amadeo` y facción `guardia_comarcal`):
   - Incidentes con causas reales del mundo (`hurto_desesperado` por pobreza extrema,
     `fraude_comercial` o `altercado_rivalidad` entre enemigos en la misma sala).
   - La Guardia investiga, aplica multa real ingresada directamente en `governance.treasury_silver`,
     impone detención temporal si no hay fondos o hay reincidencia, registra antecedente bi-temporal
     `antecedente_penal` (`as_of`) y eleva la sospecha ToM.
"""
from dataclasses import dataclass, asdict
from typing import Any, Dict, List, Optional


AILMENT_SPECS: Dict[str, Dict[str, Any]] = {
    "fiebre_estacional": {
        "name": "Fiebre Estacional del Valle",
        "severity": 0.60,
        "duration_ticks": 192,      # 2 días si no se trata
        "energy_drain": 0.03,
        "remedy_cost": 6.0,
        "remedy_name": "Infusión de Sauce y Tomillo",
        "contagious": True,
    },
    "agotamiento_temporal": {
        "name": "Agotamiento por Temporal",
        "severity": 0.45,
        "duration_ticks": 120,
        "energy_drain": 0.025,
        "remedy_cost": 5.0,
        "remedy_name": "Caldo Reconstituyente de Raíces",
        "contagious": False,
    },
    "catarro_humedo": {
        "name": "Catarro de Nieblas",
        "severity": 0.35,
        "duration_ticks": 144,
        "energy_drain": 0.015,
        "remedy_cost": 4.0,
        "remedy_name": "Ungüento Balsámico de Enebro",
        "contagious": True,
    },
}

CRIME_SPECS: Dict[str, Dict[str, Any]] = {
    "hurto_desesperado": {
        "label": "Hurto Menor por Necesidad",
        "fine_silver": 10.0,
        "detention_ticks": 48,
        "severity": 0.45,
    },
    "fraude_comercial": {
        "label": "Fraude Comercial y Moneda Falsa",
        "fine_silver": 22.0,
        "detention_ticks": 96,
        "severity": 0.80,
    },
    "altercado_rivalidad": {
        "label": "Altercado Público por Rivalidad",
        "fine_silver": 12.0,
        "detention_ticks": 48,
        "severity": 0.55,
    },
}


@dataclass
class AilmentRecord:
    ailment_id: str
    npc_name: str
    ailment_type: str
    started_tick: int
    expected_recovery_tick: int
    severity: float
    treated_by: Optional[str] = None
    treated_tick: Optional[int] = None
    status: str = "active"          # "active", "recovered"
    history_event_id: Optional[str] = None


@dataclass
class CrimeIncident:
    incident_id: str
    offender: str
    victim: str
    crime_type: str
    location_id: str
    description: str
    reported_tick: int
    status: str = "open"            # "open", "resolved"
    resolved_by_guard: Optional[str] = None
    resolved_tick: Optional[int] = None
    fine_collected: float = 0.0
    detained_until_tick: Optional[int] = None
    history_event_id: Optional[str] = None


class HealthAndJusticeEngine:
    """Gestiona salud/curandería y orden/justicia acoplados a tesorería, memoria bi-temporal y vínculos."""

    def __init__(self):
        self.ailments: Dict[str, AilmentRecord] = {}          # npc_name -> active/recent AilmentRecord
        self.treatments_log: List[Dict[str, Any]] = []
        self.incidents: Dict[str, CrimeIncident] = {}
        self.detained_until: Dict[str, int] = {}              # npc_name -> tick hasta fin de arresto
        self.total_fines_collected: float = 0.0
        self._ailment_counter: int = 0
        self._incident_counter: int = 0

    @staticmethod
    def is_healer(npc_dict: Dict[str, Any]) -> bool:
        r = (npc_dict.get("role") or "").lower()
        return any(k in r for k in ("curand", "botic", "herbor", "sanad", "médic", "medic", "alquim"))

    @staticmethod
    def is_guard(npc_dict: Dict[str, Any]) -> bool:
        if npc_dict.get("faction_id") in ("guardia_comarcal", "senado_patricio", "ayuntamiento_civico", "asamblea_estacion_helios"):
            return True
        r = (npc_dict.get("role") or "").lower()
        return any(k in r for k in (
            "guardia", "sargento", "capitán", "capitan", "rondador", "centinela", "vigía", "vigia", "patrull",
            "centuri", "legion", "polic", "inspector", "protección", "proteccion", "comandant", "seguridad",
        ))

    def get_healers(self, npcs: Dict[str, Dict[str, Any]]) -> List[str]:
        return [n for n, d in npcs.items() if self.is_healer(d)]

    def get_guards(self, npcs: Dict[str, Dict[str, Any]]) -> List[str]:
        return [n for n, d in npcs.items() if self.is_guard(d)]

    def is_sick(self, npc_name: str) -> bool:
        a = self.ailments.get(npc_name)
        return bool(a and a.status == "active")

    def is_detained(self, npc_name: str, current_tick: int) -> bool:
        return self.detained_until.get(npc_name, -1) > current_tick

    # =========================================================================
    # 1. SUB-MÓDULO DE SALUD Y CURANDERÍA
    # =========================================================================
    @staticmethod
    def _resolve_ailment_spec(ailment_type: str, world_server: Any) -> Dict[str, Any]:
        if ailment_type in AILMENT_SPECS:
            return AILMENT_SPECS[ailment_type]
        ep = getattr(world_server, "era_package", None)
        endemic = list((getattr(ep, "environmental_risks", None) or {}).get("endemic_ailments") or [])
        if ailment_type in endemic:
            pretty = ailment_type.replace("_", " ").capitalize()
            remedy = (
                "Protocolo Clínico y Electrolitos" if getattr(ep, "era_id", "") in ("contemporary_2026", "future_2500")
                else "Tratamiento Restaurador Local"
            )
            return {
                "name": pretty,
                "severity": 0.50,
                "duration_ticks": 144,
                "energy_drain": 0.025,
                "remedy_cost": 6.0,
                "remedy_name": remedy,
                "contagious": ("fiebre" in ailment_type or "gripe" in ailment_type),
            }
        return AILMENT_SPECS["fiebre_estacional"]

    def infect_npc(self, npc_name: str, ailment_type: str, world_server: Any,
                   tick: int, cause: str = "exposición climática") -> Dict[str, Any]:
        if npc_name not in world_server.npcs:
            return {"success": False, "reason": f"NPC '{npc_name}' no existe."}
        if self.is_sick(npc_name):
            return {"success": False, "reason": f"{npc_name} ya tiene una dolencia activa."}
        ep = getattr(world_server, "era_package", None)
        endemic = list((getattr(ep, "environmental_risks", None) or {}).get("endemic_ailments") or [])
        if ailment_type == "auto" and endemic:
            ailment_type = endemic[0]
        spec = self._resolve_ailment_spec(ailment_type, world_server)
        resolved_type = ailment_type if (ailment_type in AILMENT_SPECS or ailment_type in endemic) else "fiebre_estacional"
        self._ailment_counter += 1
        rec = AilmentRecord(
            ailment_id=f"ail_{tick}_{self._ailment_counter:03d}",
            npc_name=npc_name,
            ailment_type=resolved_type,
            started_tick=tick,
            expected_recovery_tick=tick + spec["duration_ticks"],
            severity=spec["severity"],
            status="active",
        )
        self.ailments[npc_name] = rec
        world_server.npcs[npc_name]["health_status"] = rec.ailment_type

        ag = world_server.active_agents.get(npc_name)
        if ag:
            ag.drives.energy = round(max(0.10, ag.drives.energy - 0.20), 3)
            ag.sheet.emotions.apply_emotional_event(delta_pleasure=-0.25, delta_arousal=-0.05, delta_dominance=-0.10)
            cx = getattr(ag.memory, "cortex", None)
            if cx:
                cx.bi_temporal.assert_fact(
                    subject=npc_name, predicate="estado_salud", object_value=f"enfermo ({spec['name']})",
                    tick=tick, source_type="direct_observation", source_agent=npc_name, confidence=0.98,
                    tags=["salud", "enfermedad"],
                )
                cx.record_event(
                    event_text=f"Salud (T-{tick}): contraje '{spec['name']}' por {cause}. Necesito reposo o atención de boticaria.",
                    tick=tick, importance=0.72, valence=-0.45,
                    entities=[npc_name, "salud", spec["name"]], provenance="direct_experience", lazy_embed=True,
                )

        from core.era_engine import era_terms
        terms = era_terms(world_server)
        # Si hay >= 3 enfermos simultáneos, lanzar atractor dinámico de brote sanitario
        active_sick = sum(1 for a in self.ailments.values() if a.status == "active")
        if active_sick >= 3 and hasattr(world_server.simulation, "narrative_fields"):
            hub_biome = getattr(getattr(world_server, "topology", None), "hub_biome_id", "valle")
            hub_loc = next(
                (l for l in world_server.locations.values() if l.region == hub_biome),
                next(iter(world_server.locations.values()), None),
            )
            world_server.simulation.narrative_fields.spawn_dynamic_attractor(
                attractor_id="attr_brote_salud",
                title=f"Brote Estacional en {terms['settlement_name']}: Alerta Sanitaria",
                description=f"Se registran {active_sick} habitantes con síntomas estacionales; el personal sanitario prepara remedios.",
                location_id=hub_loc.id if hub_loc else "plaza_valle",
                location_name=hub_loc.name if hub_loc else "Plaza Central",
                thematic_tags=["salud", "curacion", "sanidad", "familia", "solidaridad"],
                valence_impact=-0.25,
                intensity=0.82,
                expires_at_tick=tick + 96,
            )

        if hasattr(world_server, "world_history"):
            loc_id = world_server.npcs[npc_name].get("current_location", "world")
            ev_h = world_server.world_history.record_event(
                event_type="crisis" if active_sick >= 3 else "health_event",
                tick=tick,
                calendar_year=world_server.chronos.calendar_year,
                location_id=loc_id,
                region=world_server.locations[loc_id].region if loc_id in world_server.locations else "global",
                action_summary=f"{npc_name} contrae '{spec['name']}' por {cause} (enfermos activos: {active_sick}).",
                participants=[npc_name],
                participant_roles={npc_name: "patient"},
                preconditions={"cause": cause, "active_sick": active_sick},
                sources=["medical_registry", "witness_testimony"],
                certainty=0.93 if active_sick >= 3 else 0.90,
                duration_ticks=max(24, int(spec.get("duration_ticks", 48))),
                metadata={"ailment_id": rec.ailment_id, "ailment_type": rec.ailment_type, "active_sick": active_sick},
            )
            rec.history_event_id = ev_h.event_id
        return {"success": True, "ailment": asdict(rec)}

    def treat_patient(self, healer_name: str, patient_name: str,
                      world_server: Any, tick: int) -> Dict[str, Any]:
        """Una curandera/boticaria atiende a un enfermo, cobra tarifa solidaria y registra la curación."""
        if healer_name not in world_server.npcs or patient_name not in world_server.npcs:
            return {"success": False, "reason": "Curandera o paciente no encontrado."}
        if not self.is_healer(world_server.npcs[healer_name]):
            return {"success": False, "reason": f"{healer_name} no tiene oficio sanitario/boticario."}
        ail = self.ailments.get(patient_name)
        if not ail or ail.status != "active":
            return {"success": False, "reason": f"{patient_name} no presenta ninguna dolencia activa."}

        spec = self._resolve_ailment_spec(ail.ailment_type, world_server)
        fee = float(spec["remedy_cost"])
        kin = getattr(world_server, "kinship", None)
        is_family = bool(kin and kin.get_relationship(healer_name, patient_name)["code"] in ("spouse", "parent", "child", "sibling"))

        h_ag = world_server.get_or_create_full_agent(healer_name)
        p_ag = world_server.get_or_create_full_agent(patient_name)

        paid = 0.0
        tax_paid = 0.0
        if p_ag and h_ag:
            if not is_family and p_ag.sheet.inventory.silver_coins >= fee + 2.0:
                paid = fee
                p_ag.sheet.inventory.silver_coins = round(p_ag.sheet.inventory.silver_coins - paid, 2)
                if hasattr(world_server, "governance"):
                    tax_paid = world_server.governance.collect_tax(paid, reason="boticaria")
                h_ag.sheet.inventory.silver_coins = round(h_ag.sheet.inventory.silver_coins + max(0.0, paid - tax_paid), 2)

            # Recuperación real del paciente y gratitud
            p_ag.drives.energy = round(min(1.0, p_ag.drives.energy + 0.35), 3)
            p_ag.sheet.emotions.apply_emotional_event(delta_pleasure=+0.38, delta_arousal=+0.05, delta_dominance=+0.10)
            p_ag.sheet.institutions.moral_ledger.record_favor(
                healer_name, 0.45, f"Me curó '{spec['name']}' con {spec['remedy_name']} (T-{tick})."
            )
            from core.era_engine import era_terms
            csym = era_terms(world_server)["currency_symbol"]
            for ag, txt in (
                (p_ag, f"Curación (T-{tick}): {healer_name} me trató '{spec['name']}' con {spec['remedy_name']} ({'gratis por solidaridad' if paid == 0 else f'{paid:.1f} {csym}'})."),
                (h_ag, f"Atención sanitaria (T-{tick}): curé a {patient_name} de '{spec['name']}' aplicando {spec['remedy_name']}."),
            ):
                cx = getattr(ag.memory, "cortex", None)
                if cx:
                    cx.record_event(
                        event_text=txt, tick=tick, importance=0.76, valence=+0.50,
                        entities=[healer_name, patient_name, "curacion", "salud"],
                        provenance="direct_experience", lazy_embed=True,
                    )
            p_cx = getattr(p_ag.memory, "cortex", None)
            if p_cx:
                p_cx.bi_temporal.assert_fact(
                    subject=patient_name, predicate="estado_salud", object_value=f"sano (curado por {healer_name})",
                    tick=tick, source_type="direct_observation", source_agent=healer_name, confidence=0.98,
                    tags=["salud", "curacion"],
                )

        if hasattr(world_server, "social_bonds"):
            world_server.social_bonds.record_social_interaction(
                healer_name, patient_name, delta_affinity=+0.22, delta_trust=+0.25, delta_respect=+0.20,
                tick=tick, kinship=kin,
            )

        ail.status = "recovered"
        ail.treated_by = healer_name
        ail.treated_tick = tick
        world_server.npcs[patient_name]["health_status"] = "sano"

        rec_log = {
            "tick": tick,
            "healer": healer_name,
            "patient": patient_name,
            "ailment": ail.ailment_type,
            "remedy": spec["remedy_name"],
            "fee_paid": paid,
            "tax_paid": tax_paid,
        }
        self.treatments_log.append(rec_log)
        if len(self.treatments_log) > 60:
            self.treatments_log = self.treatments_log[-60:]
        if hasattr(world_server, "world_history"):
            loc_id = world_server.npcs[patient_name].get("current_location", "world")
            reg = world_server.locations[loc_id].region if loc_id in world_server.locations else "global"
            causes_h = [ail.history_event_id] if getattr(ail, "history_event_id", None) else []
            world_server.world_history.record_event(
                event_type="social_aid",
                tick=tick,
                calendar_year=world_server.chronos.calendar_year,
                location_id=loc_id,
                region=reg,
                action_summary=f"{healer_name} cura a {patient_name} de '{spec['name']}' con {spec['remedy_name']}.",
                participants=[healer_name, patient_name],
                causes=causes_h,
                metadata={"ailment": ail.ailment_type, "fee_paid": paid},
            )
            cont = getattr(world_server, "continuity", None)
            if cont is not None and hasattr(cont, "update_regional_reputation"):
                cont.update_regional_reputation(reg, healer_name, +0.12, f"curación solidaria de {patient_name}", tick)
        return {"success": True, **rec_log}

    # =========================================================================
    # 2. SUB-MÓDULO DE JUSTICIA Y GUARDIA COMARCAL
    # =========================================================================
    def report_crime(self, offender_name: str, victim_name: str, crime_type: str,
                     location_id: str, description: str, world_server: Any,
                     tick: int) -> Dict[str, Any]:
        """Registra un incidente legal verificable para investigación de la Guardia Comarcal."""
        ctype = crime_type if crime_type in CRIME_SPECS else "hurto_desesperado"
        self._incident_counter += 1
        inc = CrimeIncident(
            incident_id=f"crm_{tick}_{self._incident_counter:03d}",
            offender=offender_name,
            victim=victim_name,
            crime_type=ctype,
            location_id=location_id,
            description=description,
            reported_tick=tick,
            status="open",
        )
        self.incidents[inc.incident_id] = inc
        if len(self.incidents) > 80:
            oldest_keys = list(self.incidents.keys())[:-80]
            for k in oldest_keys:
                self.incidents.pop(k, None)

        # Afectar vínculo víctima <-> infractor y MoralLedger
        if victim_name in world_server.npcs and offender_name in world_server.npcs and victim_name != offender_name:
            if hasattr(world_server, "social_bonds"):
                world_server.social_bonds.record_social_interaction(
                    victim_name, offender_name, delta_affinity=-0.45, delta_trust=-0.50, delta_respect=-0.35,
                    tick=tick, kinship=getattr(world_server, "kinship", None),
                )
            v_ag = world_server.active_agents.get(victim_name)
            if v_ag:
                v_ag.sheet.institutions.moral_ledger.record_grievance(
                    offender_name, CRIME_SPECS[ctype]["severity"], f"Denunció {CRIME_SPECS[ctype]['label']}: {description}"
                )

        if hasattr(world_server, "world_history"):
            wh = world_server.world_history
            reg = world_server.locations[location_id].region if location_id in world_server.locations else "global"
            tpd = int(getattr(world_server.chronos, "ticks_per_day", 96))
            crime_causes = wh.find_recent_events_by_type(
                ["economic_crisis", "conflict"], current_tick=tick, max_age_ticks=tpd * 14, limit=2
            ) if hasattr(wh, "find_recent_events_by_type") else []
            ev_c = wh.record_event(
                event_type="crime",
                tick=tick,
                calendar_year=world_server.chronos.calendar_year,
                location_id=location_id,
                region=reg,
                action_summary=f"Denuncia de {CRIME_SPECS[ctype]['label']}: {offender_name} contra {victim_name} ({description}).",
                participants=[offender_name, victim_name],
                participant_roles={offender_name: "actor", victim_name: "victim"},
                preconditions={"crime_type": ctype, "location_id": location_id},
                causes=crime_causes,
                sources=["witness_testimony", "community_report"],
                certainty=0.68,
                duration_ticks=4,
                metadata={"incident_id": inc.incident_id, "crime_type": ctype},
            )
            inc.history_event_id = ev_c.event_id
            # Rumor local divergente: la rumorología exagera el incidente sin alterar el hecho real (PFC §10.4)
            wh.record_perception(
                event_id=ev_c.event_id,
                observer=f"Rumores de {reg}",
                belief_text=f"Corre el rumor en {reg} de que {offender_name} protagonizó un grave escándalo contra {victim_name}.",
                tick=tick,
                distortion_type="rumor",
            )
        return {"success": True, "incident": asdict(inc)}

    def investigate_and_enforce(self, guard_name: str, incident_id: str,
                                world_server: Any, tick: int) -> Dict[str, Any]:
        """Un miembro de la Guardia Comarcal resuelve una denuncia: cobra multa a tesorería o aplica detención."""
        if guard_name not in world_server.npcs or not self.is_guard(world_server.npcs[guard_name]):
            return {"success": False, "reason": f"'{guard_name}' no tiene autoridad de seguridad/orden en esta época."}
        inc = self.incidents.get(incident_id)
        if not inc or inc.status != "open":
            return {"success": False, "reason": f"Incidente '{incident_id}' no abierto o inexistente."}

        spec = CRIME_SPECS.get(inc.crime_type, CRIME_SPECS["hurto_desesperado"])
        fine = float(spec["fine_silver"])
        det_ticks = int(spec["detention_ticks"])

        guard_ag = world_server.get_or_create_full_agent(guard_name)
        off_ag = world_server.active_agents.get(inc.offender) or (
            world_server.get_or_create_full_agent(inc.offender) if inc.offender in world_server.npcs else None
        )

        fine_paid = 0.0
        detained_until = None
        from core.era_engine import era_terms
        csym = era_terms(world_server)["currency_symbol"]
        if off_ag is not None:
            avail = float(off_ag.sheet.inventory.silver_coins)
            if avail >= fine:
                fine_paid = fine
                off_ag.sheet.inventory.silver_coins = round(avail - fine_paid, 2)
            else:
                # Multa parcial + detención temporal por insolvencia
                fine_paid = round(max(0.0, avail - 2.0), 2)
                off_ag.sheet.inventory.silver_coins = round(avail - fine_paid, 2)
                detained_until = tick + det_ticks
                self.detained_until[inc.offender] = detained_until

            off_ag.sheet.emotions.apply_emotional_event(delta_pleasure=-0.30, delta_arousal=+0.20, delta_dominance=-0.25)
            o_cx = getattr(off_ag.memory, "cortex", None)
            if o_cx:
                o_cx.bi_temporal.assert_fact(
                    subject=inc.offender, predicate="antecedente_penal",
                    object_value=f"sancionado por {spec['label']} (multa {fine_paid:.1f} {csym}" + (f", detención hasta T-{detained_until})" if detained_until else ")"),
                    tick=tick, source_type="direct_observation", source_agent=guard_name, confidence=0.99,
                    tags=["justicia", "guardia", "antecedente"],
                )
                ev = o_cx.record_event(
                    event_text=f"Sanción legal (T-{tick}): {guard_name} me impuso {fine_paid:.1f} {csym} de multa por {spec['label']}.",
                    tick=tick, importance=0.84, valence=-0.60,
                    entities=[inc.offender, guard_name, "justicia", "multa"],
                    provenance="direct_experience", lazy_embed=True,
                )
                ev.metadata["protected_landmark"] = True

        # Ingresar multa en la Tesorería Comunal real
        if fine_paid > 0.0 and hasattr(world_server, "governance"):
            world_server.governance.deposit_tithe(fine_paid)
            self.total_fines_collected = round(self.total_fines_collected + fine_paid, 2)

        # Registrar resolución en el córtex del guardia y subir sospecha ToM hacia el infractor
        if guard_ag:
            if hasattr(guard_ag.sheet, "tom"):
                tm = guard_ag.sheet.tom.get_or_create_model(inc.offender, default_intent="Infractor sancionado")
                tm.suspicion_level = min(1.0, max(tm.suspicion_level, 0.55))
            g_cx = getattr(guard_ag.memory, "cortex", None)
            if g_cx:
                g_cx.bi_temporal.assert_fact(
                    subject=inc.offender, predicate="antecedente_penal",
                    object_value=f"{spec['label']} resuelto en T-{tick} (multa {fine_paid:.1f} {csym})",
                    tick=tick, source_type="direct_observation", source_agent=guard_name, confidence=0.98,
                    tags=["justicia", "guardia"],
                )
                g_cx.record_event(
                    event_text=f"Patrulla y Justicia (T-{tick}): resolví denuncia contra {inc.offender} ({spec['label']}); recaudados {fine_paid:.1f} {csym} para la tesorería.",
                    tick=tick, importance=0.76, valence=+0.20,
                    entities=[guard_name, inc.offender, inc.victim, "justicia"],
                    provenance="direct_experience", lazy_embed=True,
                )

        inc.status = "resolved"
        inc.resolved_by_guard = guard_name
        inc.resolved_tick = tick
        inc.fine_collected = fine_paid
        inc.detained_until_tick = detained_until

        if hasattr(world_server, "world_history"):
            reg = world_server.locations[inc.location_id].region if inc.location_id in world_server.locations else "global"
            causes_enf = [inc.history_event_id] if getattr(inc, "history_event_id", None) else []
            world_server.world_history.record_event(
                event_type="legal_enforcement",
                tick=tick,
                calendar_year=world_server.chronos.calendar_year,
                location_id=inc.location_id,
                region=reg,
                action_summary=(
                    f"{guard_name} resuelve incidente '{inc.incident_id}' ({spec['label']}) contra {inc.offender}: "
                    f"multa {fine_paid:.1f}" + (f", detención hasta T-{detained_until}." if detained_until else ".")
                ),
                participants=[guard_name, inc.offender, inc.victim],
                participant_roles={guard_name: "actor", inc.offender: "affected", inc.victim: "victim"},
                causes=causes_enf,
                sources=["guard_ledger", "institutional_archive"],
                certainty=0.97,
                duration_ticks=max(4, det_ticks if detained_until else 6),
                metadata={"incident_id": inc.incident_id, "fine_collected": fine_paid, "detained_until": detained_until},
            )
            cont = getattr(world_server, "continuity", None)
            if cont is not None and hasattr(cont, "update_regional_reputation"):
                cont.update_regional_reputation(reg, inc.offender, -0.22, f"sanción por {spec['label']}", tick)

        return {
            "success": True,
            "incident": asdict(inc),
            "fine_collected": fine_paid,
            "detained_until_tick": detained_until,
            "treasury_after": world_server.governance.treasury_silver if hasattr(world_server, "governance") else 0.0,
        }

    # =========================================================================
    # 3. CICLO AUTÓNOMO LIGERO (EN CADA TICK DE SIMULACIÓN)
    # =========================================================================
    def tick_health_and_justice(self, world_server: Any, cur_tick: int, time_str: str) -> List[Dict[str, Any]]:
        """Actualiza dolencias, permite que boticarias curen enfermos y que la Guardia resuelva incidentes."""
        events: List[Dict[str, Any]] = []

        # 1. Recuperación natural y drenaje suave en enfermos activos
        for name, ail in list(self.ailments.items()):
            if ail.status != "active":
                continue
            if cur_tick >= ail.expected_recovery_tick:
                ail.status = "recovered"
                if name in world_server.npcs:
                    world_server.npcs[name]["health_status"] = "sano"
                continue
            ag = world_server.active_agents.get(name)
            if ag and cur_tick % 8 == 0:
                drain = self._resolve_ailment_spec(ail.ailment_type, world_server).get("energy_drain", 0.02)
                ag.drives.energy = round(max(0.08, ag.drives.energy - drain), 3)

        # 2. Cada 48 ticks (12h): comprobar exposición a temporal severo, atención de boticarias y patrulla de guardia
        if cur_tick % 48 != 0:
            return events

        # 2a. Riesgo realista de agotamiento/catarro para agentes hidratados con energía muy baja bajo clima severo
        severe_set = {"tormenta", "nieve", "viento_fuerte", "ola_calor"}
        for name, ag in list(world_server.active_agents.items()):
            if self.is_sick(name) or self.is_healer(world_server.npcs.get(name, {})):
                continue
            loc = world_server.locations.get(world_server.npcs.get(name, {}).get("current_location", ""))
            w_id = world_server.chronos.biome_weathers.get(loc.region, "despejado") if loc else "despejado"
            if w_id in severe_set and ag.drives.energy < 0.30:
                era_id_now = getattr(getattr(world_server, "era_package", None), "era_id", "aethelgard_medieval")
                ail_pick = "agotamiento_temporal" if era_id_now == "aethelgard_medieval" else "auto"
                r = self.infect_npc(name, ail_pick, world_server, cur_tick, cause=f"temporal '{w_id}' con fatiga")
                if r.get("success"):
                    events.append({
                        "type": "health_ailment",
                        "tick": cur_tick,
                        "time_str": time_str,
                        "icon": "🤒",
                        "actor": name,
                        "message": f"🤒 [{time_str} | SALUD] {name} sufrió agotamiento por temporal ({w_id}).",
                    })
                break  # máx 1 nuevo caso por ventana de 12h

        from core.era_engine import era_terms
        csym = era_terms(world_server)["currency_symbol"]
        # 2b. Curanderas atienden automáticamente al primer paciente enfermo disponible
        healers = self.get_healers(world_server.npcs)
        if healers:
            healer_pick = "Elena" if "Elena" in healers else healers[0]
            sick_list = [a.npc_name for a in self.ailments.values() if a.status == "active" and a.npc_name in world_server.npcs]
            if sick_list:
                t_res = self.treat_patient(healer_pick, sick_list[0], world_server, cur_tick)
                if t_res.get("success"):
                    events.append({
                        "type": "healer_treatment",
                        "tick": cur_tick,
                        "time_str": time_str,
                        "icon": "🌿",
                        "actor": healer_pick,
                        "patient": sick_list[0],
                        "message": f"🌿 [{time_str} | SALUD] {healer_pick} curó a {sick_list[0]} con {t_res['remedy']} ({t_res['fee_paid']:.1f} {csym}).",
                    })

        # 2c. Incidentes emergentes por pobreza extrema o enemistad grave (acotado)
        open_incidents = [i for i in self.incidents.values() if i.status == "open"]
        if len(open_incidents) < 2:
            for name, ag in list(world_server.active_agents.items()):
                if self.is_guard(world_server.npcs.get(name, {})) or self.is_detained(name, cur_tick):
                    continue
                if ag.sheet.inventory.silver_coins < 3.5 and getattr(ag.drives, "sustenance", 0.5) < 0.30:
                    fallback_loc = next(iter(world_server.locations.keys()), "plaza_valle")
                    loc_id = world_server.npcs.get(name, {}).get("current_location", fallback_loc)
                    rep = self.report_crime(
                        offender_name=name, victim_name="Mercado Comunal",
                        crime_type="hurto_desesperado", location_id=loc_id,
                        description=f"Intentó sustraer víveres por necesidad extrema ({ag.sheet.inventory.silver_coins:.1f} {csym}).",
                        world_server=world_server, tick=cur_tick,
                    )
                    if rep.get("success"):
                        open_incidents.append(self.incidents[rep["incident"]["incident_id"]])
                        events.append({
                            "type": "crime_reported",
                            "tick": cur_tick,
                            "time_str": time_str,
                            "icon": "🚨",
                            "actor": name,
                            "message": f"🚨 [{time_str} | JUSTICIA] Denunciado hurto menor de {name} en '{loc_id}'.",
                        })
                    break

        # 2d. Guardia Comarcal resuelve el incidente abierto más antiguo
        guards = self.get_guards(world_server.npcs)
        if guards and open_incidents:
            guard_pick = "Belisario" if "Belisario" in guards else guards[0]
            inc = open_incidents[0]
            enf = self.investigate_and_enforce(guard_pick, inc.incident_id, world_server, cur_tick)
            if enf.get("success"):
                events.append({
                    "type": "justice_enforced",
                    "tick": cur_tick,
                    "time_str": time_str,
                    "icon": "🛡️",
                    "actor": guard_pick,
                    "offender": inc.offender,
                    "fine_collected": enf["fine_collected"],
                    "message": (
                        f"🛡️ [{time_str} | JUSTICIA] {guard_pick} resolvió {inc.crime_type} contra {inc.offender} "
                        f"(multa: {enf['fine_collected']:.1f} {csym} a tesorería)."
                    ),
                })

        return events

    def get_snapshot(self, current_tick: int = 0) -> Dict[str, Any]:
        active_ailments = [asdict(a) for a in self.ailments.values() if a.status == "active"]
        open_inc = [asdict(i) for i in self.incidents.values() if i.status == "open"]
        resolved_inc = [asdict(i) for i in self.incidents.values() if i.status == "resolved"]
        detained_now = [n for n, until in self.detained_until.items() if until > current_tick]
        return {
            "active_ailments_count": len(active_ailments),
            "active_ailments": active_ailments,
            "total_treatments": len(self.treatments_log),
            "recent_treatments": self.treatments_log[-8:],
            "open_incidents_count": len(open_inc),
            "resolved_incidents_count": len(resolved_inc),
            "total_fines_collected": round(self.total_fines_collected, 2),
            "detained_now": detained_now,
            "recent_incidents": [asdict(i) for i in list(self.incidents.values())[-10:]],
        }

    def to_dict(self) -> Dict[str, Any]:
        return {
            "ailments": {k: asdict(v) for k, v in self.ailments.items()},
            "treatments_log": self.treatments_log[-40:],
            "incidents": {k: asdict(v) for k, v in self.incidents.items()},
            "detained_until": self.detained_until,
            "total_fines_collected": self.total_fines_collected,
            "_ailment_counter": self._ailment_counter,
            "_incident_counter": self._incident_counter,
        }

    def load_dict(self, data: Dict[str, Any], world_server: Optional[Any] = None):
        if not isinstance(data, dict):
            return
        self.ailments = {k: AilmentRecord(**v) for k, v in data.get("ailments", {}).items()}
        self.treatments_log = list(data.get("treatments_log", []))
        self.incidents = {k: CrimeIncident(**v) for k, v in data.get("incidents", {}).items()}
        self.detained_until = {k: int(v) for k, v in data.get("detained_until", {}).items()}
        self.total_fines_collected = float(data.get("total_fines_collected", 0.0))
        self._ailment_counter = int(data.get("_ailment_counter", len(self.ailments)))
        self._incident_counter = int(data.get("_incident_counter", len(self.incidents)))
        if world_server is not None:
            for name, ail in self.ailments.items():
                if name in world_server.npcs:
                    world_server.npcs[name]["health_status"] = ail.ailment_type if ail.status == "active" else "sano"
