"""
Motor de Gobernanza Emergente, Facciones, Leyes Bi-Temporales y Tesorería Comunal
(core/governance_engine.py — Fase 6, inspirado en Project Sid arXiv:2411.00114 y AgentSociety arXiv:2502.08691).

Características verificables acopladas al córtex cognitivo de los NPCs:
1. 4 Facciones / Gremios reales asignados a los 205 habitantes de Aethelgard según oficio y bioma.
2. Políticas públicas vigentes con historial bi-temporal (impuesto sobre ventas, arancel de caravanas,
   subsidio de emergencia en escasez, tope solidario de precios y embargos/boicots gremiales).
3. Tesorería Comunal real alimentada por impuestos/aranceles/diezmo y gastada en subsidios u obras en solares.
4. Asambleas y votaciones emergentes: un NPC propone una moción basada en el estado real del mundo,
   y cada participante vota de forma racional y auditable según su facción, plata, valores, memoria
   bi-temporal y sospecha ToM hacia el proponente.
5. Las leyes aprobadas alteran la economía al instante y se asientan en la memoria bi-temporal de los NPCs.
"""
from dataclasses import dataclass, field, asdict
from typing import Any, Dict, List, Optional, Tuple


FACTIONS_CATALOG: Dict[str, Dict[str, Any]] = {
    "gremio_artesanos": {
        "id": "gremio_artesanos",
        "name": "Gremio de Artesanos y Obradores del Valle",
        "icon": "🔨",
        "priorities": ["precios_justos", "impuestos_bajos", "subsidio_escasez", "obras_comunales"],
        "preferred_tax_max": 0.10,
    },
    "camara_mercantil": {
        "id": "camara_mercantil",
        "name": "Cámara Mercantil y Aduanas de Bahiagris",
        "icon": "⚖️",
        "priorities": ["libre_precio", "tesoreria_solida", "aranceles", "contratos"],
        "preferred_tax_max": 0.16,
    },
    "guardia_comarcal": {
        "id": "guardia_comarcal",
        "name": "Guardia Comarcal y Patrulla de Pasos",
        "icon": "🛡️",
        "priorities": ["orden", "tesoreria_solida", "boicot_estafadores", "obras_comunales"],
        "preferred_tax_max": 0.15,
    },
    "circulo_erudito": {
        "id": "circulo_erudito",
        "name": "Círculo Erudito y Sacerdotal del Alba",
        "icon": "📜",
        "priorities": ["solidaridad", "subsidio_escasez", "libertad", "obras_comunales"],
        "preferred_tax_max": 0.12,
    },
}


def assign_faction_for_npc(role: str, biome_id: str = "valle") -> str:
    """Asigna de forma determinista y coherente una facción real de Aethelgard según oficio y bioma."""
    r = (role or "").lower()
    if any(k in r for k in ("guardia", "sargento", "capitán", "capitan", "rondador", "centinela", "vigía", "vigia", "patrull", "explor", "cazad", "milici")):
        return "guardia_comarcal"
    if any(k in r for k in ("tasador", "aduan", "banquer", "mercader", "comerc", "notari", "marin", "naveg", "flet", "barquer", "cambist", "prestam")):
        return "camara_mercantil"
    if any(k in r for k in ("erudit", "cronist", "maestro de letras", "maestra de", "escuela", "sacerd", "curand", "botic", "herbor", "alquim", "sanad", "astrón", "astron", "bibliotec", "archiv", "agente libre", "despierto", "filósof", "sabio", "académ", "academ", "estudios")):
        return "circulo_erudito"
    if biome_id in ("costa", "isla", "fiordos") and "pesc" not in r and "panad" not in r:
        return "camara_mercantil"
    return "gremio_artesanos"


@dataclass
class PolicyChangeRecord:
    """Registro histórico bi-temporal de un cambio legislativo o fiscal."""
    policy_key: str
    old_value: Any
    new_value: Any
    enacted_tick: int
    proposed_by: str
    motion_id: str
    rationale: str


@dataclass
class VoteRecord:
    voter_name: str
    faction_id: str
    vote: str               # "YES", "NO", "ABSTAIN"
    score: float            # Utilidad política calculada (-1.0 a +1.0)
    rationale: str


@dataclass
class PoliticalMotion:
    motion_id: str
    motion_type: str        # LOWER_TAXES, RAISE_TAXES, EMERGENCY_SUBSIDY, SOLIDARITY_PRICE_CAP, COMMUNAL_BUILD_GRANT, GUILD_BOYCOTT
    title: str
    description: str
    proposer_name: str
    proposer_faction: str
    proposed_tick: int
    target_entity: Optional[str] = None     # Para GUILD_BOYCOTT o plot_id en COMMUNAL_BUILD_GRANT
    status: str = "open"                    # "open", "passed", "rejected"
    votes: List[VoteRecord] = field(default_factory=list)
    yes_count: int = 0
    no_count: int = 0
    abstain_count: int = 0
    enacted_summary: str = ""


class GovernanceEngine:
    """Motor institucional universal de facciones, política fiscal, tesorería, votaciones y embargos."""

    def __init__(self, factions_catalog: Optional[Dict[str, Dict[str, Any]]] = None,
                 era_package: Optional[Any] = None):
        self.era_package = era_package
        self.factions_catalog: Dict[str, Dict[str, Any]] = (
            dict(factions_catalog)
            if factions_catalog
            else (dict(era_package.factions) if era_package is not None else dict(FACTIONS_CATALOG))
        )
        self.treasury_silver: float = 120.0
        self.sales_tax_rate: float = 0.08           # 8% inicial sobre ventas
        self.caravan_tariff_rate: float = 0.05      # 5% inicial sobre aranceles
        self.flour_subsidy_active: bool = False
        self.flour_subsidy_until_tick: int = -1
        self.price_cap_multiplier: float = 3.5      # 3.5x normal; 2.0x si se aprueba tope solidario
        self.boycotted_entities: Dict[str, Dict[str, Any]] = {}
        self.policy_history: List[PolicyChangeRecord] = []
        self.motions_history: List[PoliticalMotion] = []
        self.npc_factions: Dict[str, str] = {}
        self._motion_counter: int = 0
        self.last_assembly_tick: int = -9999
        self.total_tax_collected: float = 0.0
        self.total_subsidies_paid: float = 0.0
        self.total_communal_grants_paid: float = 0.0

    def _faction_priorities(self, faction_id: str) -> List[str]:
        meta = self.factions_catalog.get(faction_id, {})
        return list(meta.get("priorities", []))

    def _resolve_faction_id(self, role: str, biome_id: str = "valle") -> str:
        if self.era_package is not None and hasattr(self.era_package, "assign_faction_for_role"):
            return self.era_package.assign_faction_for_role(role, biome_id)
        if set(self.factions_catalog.keys()) == set(FACTIONS_CATALOG.keys()):
            return assign_faction_for_npc(role, biome_id)
        r_low = (role or "").lower()
        for fid, fmeta in self.factions_catalog.items():
            if any(k.lower() in r_low for k in fmeta.get("role_keywords", [])):
                return fid
        for fid, fmeta in self.factions_catalog.items():
            if fmeta.get("is_default"):
                return fid
        return next(iter(self.factions_catalog.keys()))

    def register_population_factions(self, npcs: Dict[str, Dict[str, Any]], locations: Dict[str, Any]):
        """Asigna a todos los habitantes su facción política/gremial según el EraPackage vigente."""
        for name, npc in npcs.items():
            w_loc = locations.get(npc.get("workplace_id", ""))
            biome = w_loc.region if w_loc else "valle"
            fid = self._resolve_faction_id(npc.get("role", ""), biome)
            self.npc_factions[name] = fid
            npc["faction_id"] = fid
            npc["faction_name"] = self.factions_catalog[fid]["name"]

    def remap_factions_for_era(self, new_era_package: Any, faction_map: Dict[str, str],
                               npcs: Dict[str, Dict[str, Any]], locations: Dict[str, Any]) -> int:
        """Migra facciones existentes al cambiar de EraPackage sin perder población ni historial."""
        self.era_package = new_era_package
        self.factions_catalog = dict(new_era_package.factions)
        remapped = 0
        for name, npc in npcs.items():
            old_fid = self.npc_factions.get(name) or npc.get("faction_id", "")
            new_fid = faction_map.get(old_fid)
            if not new_fid or new_fid not in self.factions_catalog:
                w_loc = locations.get(npc.get("workplace_id", ""))
                biome = w_loc.region if w_loc else ""
                new_fid = self._resolve_faction_id(npc.get("role", ""), biome)
            self.npc_factions[name] = new_fid
            npc["faction_id"] = new_fid
            npc["faction_name"] = self.factions_catalog[new_fid]["name"]
            remapped += 1
        return remapped

    def get_faction(self, npc_name: str, role: str = "", biome_id: str = "valle") -> str:
        if npc_name not in self.npc_factions or self.npc_factions[npc_name] not in self.factions_catalog:
            self.npc_factions[npc_name] = self._resolve_faction_id(role, biome_id)
        return self.npc_factions[npc_name]

    def collect_tax(self, gross_silver: float, reason: str = "venta") -> float:
        """Recauda impuesto vigente sobre una transacción y lo ingresa en la tesorería comunal."""
        tax = round(max(0.0, float(gross_silver) * self.sales_tax_rate), 2)
        if tax > 0:
            self.treasury_silver = round(self.treasury_silver + tax, 2)
            self.total_tax_collected = round(self.total_tax_collected + tax, 2)
        return tax

    def deposit_tithe(self, amount: float):
        """Ingresa diezmo gremial o contribución en la tesorería comunal."""
        amt = round(max(0.0, float(amount)), 2)
        if amt > 0:
            self.treasury_silver = round(self.treasury_silver + amt, 2)
            self.total_tax_collected = round(self.total_tax_collected + amt, 2)

    def _era_labels(self, city_market: Optional[Any] = None) -> Dict[str, Any]:
        ep = self.era_package
        econ = (getattr(ep, "economy_config", None) or {}) if ep is not None else {}
        staples = list(econ.get("staple_commodity_ids") or getattr(city_market, "staple_commodity_ids", None) or ["harina", "trigo"])
        world_name = (ep.get_lexicon_term("world_name", ep.name) if ep is not None else "Aethelgard")
        csym = ep.currency.symbol if (ep is not None and getattr(ep, "currency", None)) else "MP"
        tpd = int(ep.calendar.ticks_per_day) if (ep is not None and getattr(ep, "calendar", None)) else 96
        return {
            "staples": staples,
            "subsidy_label": econ.get("subsidy_label") or "Subsidio de Emergencia de Suministros Básicos",
            "tariff_label": econ.get("tariff_label") or "Arancel Comercial",
            "world_name": world_name,
            "csym": csym,
            "tpd": max(1, tpd),
        }

    def tick_policies(self, current_tick: int) -> List[str]:
        """Mantiene vigentes o vence políticas temporales financiadas por tesorería."""
        notes: List[str] = []
        lbl = self._era_labels()
        if self.flour_subsidy_active:
            if current_tick > self.flour_subsidy_until_tick or self.treasury_silver < 10.0:
                self.flour_subsidy_active = False
                self._record_policy_change(
                    "flour_subsidy_active", True, False, current_tick,
                    "Tesorería Comunal", "auto_expiry",
                    f"{lbl['subsidy_label']} finalizado por vencimiento de plazo o límite de tesorería."
                )
                notes.append(f"{lbl['subsidy_label']} finalizado.")
            elif current_tick % lbl["tpd"] == 0:
                cost = min(self.treasury_silver, 10.0)
                self.treasury_silver = round(self.treasury_silver - cost, 2)
                self.total_subsidies_paid = round(self.total_subsidies_paid + cost, 2)
        return notes

    def is_boycotted(self, entity_name: str) -> bool:
        return entity_name.strip().lower() in self.boycotted_entities

    def _record_policy_change(self, key: str, old_val: Any, new_val: Any,
                              tick: int, proposer: str, motion_id: str, rationale: str):
        self.policy_history.append(PolicyChangeRecord(
            policy_key=key,
            old_value=old_val,
            new_value=new_val,
            enacted_tick=tick,
            proposed_by=proposer,
            motion_id=motion_id,
            rationale=rationale,
        ))
        if len(self.policy_history) > 120:
            self.policy_history = self.policy_history[-120:]

    def query_policy_as_of(self, policy_key: str, tick: int) -> Any:
        """Consulta el valor histórico vigente de una ley/tasa fiscal en un tick concreto."""
        defaults = {
            "sales_tax_rate": 0.08,
            "caravan_tariff_rate": 0.05,
            "flour_subsidy_active": False,
            "price_cap_multiplier": 3.5,
        }
        val = defaults.get(policy_key)
        for rec in self.policy_history:
            if rec.policy_key == policy_key and rec.enacted_tick <= tick:
                val = rec.new_value
        return val

    def propose_contextual_motion(self, proposer_agent: Any, world_server: Any,
                                  city_market: Optional[Any], current_tick: int,
                                  forced_type: Optional[str] = None,
                                  target_entity: Optional[str] = None) -> Optional[PoliticalMotion]:
        """
        Un NPC analiza la realidad económica, fiscal y reputacional del mundo y formula una moción legislativa concreta.
        """
        p_name = proposer_agent.name
        p_faction = self.get_faction(p_name, proposer_agent.role)
        cortex = getattr(proposer_agent.memory, "cortex", None)

        m_type = forced_type
        t_ent = target_entity

        if not m_type:
            # 1. ¿Recuerda el proponente un estafador aún NO boicoteado oficialmente?
            if cortex:
                for f in cortex.bi_temporal.query_current_facts():
                    if f.predicate in ("alerta_estafa", "reputacion_estafa") and not self.is_boycotted(f.subject):
                        m_type = "GUILD_BOYCOTT"
                        t_ent = f.subject
                        break

            # 2. ¿Hay carestía de bienes básicos de la época y fondos en tesorería?
            lbl = self._era_labels(city_market)
            if not m_type and city_market is not None:
                high_food_price = any(
                    (c is not None and c.current_price >= c.base_price * 1.45)
                    for c in (city_market.get_commodity(cid) for cid in lbl["staples"])
                )
                if high_food_price and not self.flour_subsidy_active and self.treasury_silver >= 35.0:
                    m_type = "EMERGENCY_SUBSIDY"
                elif high_food_price and self.price_cap_multiplier > 2.2:
                    m_type = "SOLIDARITY_PRICE_CAP"

            p_prios = self._faction_priorities(p_faction)

            # 3. ¿Tesorería baja y el proponente prioriza solvencia fiscal? -> Subir impuestos
            if not m_type and self.treasury_silver < 65.0 and "tesoreria_solida" in p_prios and self.sales_tax_rate < 0.18:
                m_type = "RAISE_TAXES"

            # 4. ¿Impuestos altos o proponente con poca liquidez? -> Bajar impuestos
            if not m_type and (self.sales_tax_rate >= 0.10 or proposer_agent.sheet.inventory.silver_coins < 20.0) and self.sales_tax_rate > 0.04:
                m_type = "LOWER_TAXES"

            # 5. ¿Tesorería abundante (>= 110) y solares sin construir? -> Financiar obra comunal
            if not m_type and self.treasury_silver >= 110.0:
                unbuilt = [p for p in world_server.buildable_plots.values() if not p.is_constructed]
                if unbuilt:
                    m_type = "COMMUNAL_BUILD_GRANT"
                    t_ent = unbuilt[0].id

            # 6. Fallback racional según prioridades de facción
            if not m_type:
                m_type = "LOWER_TAXES" if "impuestos_bajos" in p_prios else "RAISE_TAXES"

        self._motion_counter += 1
        mid = f"law_{current_tick}_{self._motion_counter:03d}"

        lbl = self._era_labels(city_market)
        staple_names = "/".join(lbl["staples"][:2])
        specs = {
            "LOWER_TAXES": (
                "Rebaja del Impuesto de Ventas",
                f"Reducir la tasa fiscal de {int(self.sales_tax_rate*100)}% a {int(max(0.02, self.sales_tax_rate-0.04)*100)}% para aliviar la economía local.",
            ),
            "RAISE_TAXES": (
                "Incremento Fiscal para Fondo Comunal",
                f"Elevar la tasa fiscal de {int(self.sales_tax_rate*100)}% a {int(min(0.22, self.sales_tax_rate+0.04)*100)}% para reforzar la tesorería y los servicios públicos.",
            ),
            "EMERGENCY_SUBSIDY": (
                lbl["subsidy_label"],
                f"Destinar fondos de la tesorería durante 7 días para abaratar {staple_names} un 20% y reforzar el suministro.",
            ),
            "SOLIDARITY_PRICE_CAP": (
                "Edicto de Tope Solidario de Precios (2.0x)",
                "Limitar los precios máximos del mercado al doble del valor base frente a especuladores.",
            ),
            "COMMUNAL_BUILD_GRANT": (
                f"Subvención de Obra Comunal ({t_ent or 'solar_comunal'})",
                f"Invertir 35 {lbl['csym']} de la tesorería en infraestructura para impulsar el solar '{t_ent or 'solar_comunal'}'.",
            ),
            "GUILD_BOYCOTT": (
                f"Embargo Comercial Oficial contra {t_ent or 'Infractor'}",
                f"Declarar boicot comercial oficial en {lbl['world_name']} contra '{t_ent or 'Infractor'}' por fraude o acaparamiento.",
            ),
        }
        title, desc = specs.get(m_type, ("Moción Cívica", f"Propuesta legislativa de {lbl['world_name']}."))

        motion = PoliticalMotion(
            motion_id=mid,
            motion_type=m_type,
            title=title,
            description=desc,
            proposer_name=p_name,
            proposer_faction=p_faction,
            proposed_tick=current_tick,
            target_entity=t_ent,
        )
        return motion

    def evaluate_voter_decision(self, voter_agent: Any, motion: PoliticalMotion,
                                city_market: Optional[Any],
                                world_server: Optional[Any] = None) -> VoteRecord:
        """
        Cada NPC vota de forma racional y explicable a partir de su facción, plata real,
        valores nucleares, memoria bi-temporal y confianza ToM hacia el proponente.
        """
        v_name = voter_agent.name
        v_faction = self.get_faction(v_name, voter_agent.role)
        silver = float(voter_agent.sheet.inventory.silver_coins)
        vals_blob = " ".join(getattr(voter_agent.sheet.identity, "core_values", []) or []).lower()
        cortex = getattr(voter_agent.memory, "cortex", None)

        score = 0.0
        reasons: List[str] = []

        # 1. Interés económico y prioridades declarativas de facción (agnóstico a la época)
        v_prios = self._faction_priorities(v_faction)
        cur_sym = self.era_package.currency.symbol if self.era_package is not None else "MP"
        mt = motion.motion_type
        if mt == "LOWER_TAXES":
            if "impuestos_bajos" in v_prios or "solidaridad" in v_prios:
                score += 0.35
                reasons.append("defiende márgenes artesanales")
            if silver < 35.0:
                score += 0.35
                reasons.append(f"poca liquidez ({silver:.1f} {cur_sym})")
            if "tesoreria_solida" in v_prios and self.treasury_silver < 90.0:
                score -= 0.45
                reasons.append("teme desfinanciar tesorería")
        elif mt == "RAISE_TAXES":
            if "tesoreria_solida" in v_prios:
                score += 0.35
                reasons.append("prioriza solvencia fiscal")
            if self.treasury_silver < 75.0:
                score += 0.30
                reasons.append("tesorería baja")
            if "impuestos_bajos" in v_prios or silver < 25.0:
                score -= 0.45
                reasons.append("carga excesiva sobre el obrador")
        elif mt == "EMERGENCY_SUBSIDY":
            if "subsidio_escasez" in v_prios or "orden" in v_prios:
                score += 0.40
                reasons.append("protege el sustento comunal")
            if any(k in vals_blob for k in ("solidar", "hospital", "just", "comun")):
                score += 0.25
                reasons.append("valores solidarios")
            if "libre_precio" in v_prios and self.treasury_silver < 80.0:
                score -= 0.30
                reasons.append("cautela presupuestaria")
        elif mt == "SOLIDARITY_PRICE_CAP":
            if "precios_justos" in v_prios or "solidaridad" in v_prios:
                score += 0.45
                reasons.append("frena especulación en insumos")
            elif "libre_precio" in v_prios:
                score -= 0.45
                reasons.append("defiende precios libres de aduanas")
            else:
                score += 0.15
        elif mt == "COMMUNAL_BUILD_GRANT":
            if self.treasury_silver >= 80.0:
                score += 0.45
                reasons.append("tesorería permite infraestructura")
            else:
                score -= 0.40
                reasons.append("fondos insuficientes")
        elif mt == "GUILD_BOYCOTT":
            target = (motion.target_entity or "").lower()
            known_fraud = False
            if cortex:
                for f in cortex.bi_temporal.query_current_facts():
                    if f.subject.lower() == target and ("estafa" in f.predicate or "boicot" in f.predicate):
                        known_fraud = True
                        break
            if known_fraud:
                score += 0.70
                reasons.append(f"consta fraude verificado de {motion.target_entity}")
            elif any(k in vals_blob for k in ("just", "honest", "comercio justo", "dignidad")):
                score += 0.35
                reasons.append("tolerancia cero ante engaños")
            else:
                score += 0.10

        # 2. Influencia ToM y relación afectiva con el proponente
        if v_name == motion.proposer_name:
            score += 0.60
            reasons.append("proponente de la moción")
        else:
            tm = voter_agent.sheet.tom.mental_models.get(motion.proposer_name.lower()) if hasattr(voter_agent.sheet, "tom") else None
            if tm and tm.suspicion_level >= 0.35:
                score -= 0.45 * tm.suspicion_level
                reasons.append(f"desconfianza ToM hacia {motion.proposer_name}")
            if cortex:
                for rel in cortex.relations:
                    if rel.target_entity == motion.proposer_name.lower():
                        score += 0.25 * rel.sentiment
                        break
            # Fase 7: Sesgo de parentesco, amistad íntima o rivalidad social
            if world_server is not None and hasattr(world_server, "social_bonds"):
                kin = getattr(world_server, "kinship", None)
                s_delta, s_reason = world_server.social_bonds.get_political_social_bias(
                    v_name, motion.proposer_name, kinship=kin
                )
                if s_delta != 0.0:
                    score += s_delta
                    if s_reason:
                        reasons.append(s_reason)
            # v2 Bloque 12: Sesgo por reputación regional y familiar heredada del proponente (PFC §11.3, §12.2)
            if world_server is not None and hasattr(world_server, "continuity") and hasattr(world_server.continuity, "get_effective_reputation"):
                v_loc = world_server.locations.get(world_server.npcs.get(v_name, {}).get("current_location", ""))
                v_reg = v_loc.region if v_loc else None
                p_info = world_server.npcs.get(motion.proposer_name, {})
                p_fam = p_info.get("family_name") or p_info.get("family")
                rep_data = world_server.continuity.get_effective_reputation(
                    entity_name=motion.proposer_name, region=v_reg, family_name=p_fam
                )
                pol_bias = round(float(rep_data.get("commercial_bias", 0.0)) * 0.65, 3)
                if abs(pol_bias) >= 0.03:
                    score += pol_bias
                    reasons.append(f"prestigio {rep_data.get('source', 'comunitario')} de {motion.proposer_name} ({pol_bias:+.2f})")

        score = round(max(-1.0, min(1.0, score)), 3)
        if score >= 0.15:
            verdict = "YES"
        elif score <= -0.15:
            verdict = "NO"
        else:
            verdict = "ABSTAIN"

        return VoteRecord(
            voter_name=v_name,
            faction_id=v_faction,
            vote=verdict,
            score=score,
            rationale="; ".join(reasons) if reasons else "criterio prudente",
        )

    def conduct_assembly_vote(self, motion: PoliticalMotion, voter_agents: List[Any],
                              world_server: Any, city_market: Optional[Any],
                              current_tick: int) -> Dict[str, Any]:
        """Ejecuta la votación de la asamblea, promulga la ley si gana YES y actualiza los córtex bi-temporales."""
        motion.votes = [self.evaluate_voter_decision(ag, motion, city_market, world_server=world_server) for ag in voter_agents]
        motion.yes_count = sum(1 for v in motion.votes if v.vote == "YES")
        motion.no_count = sum(1 for v in motion.votes if v.vote == "NO")
        motion.abstain_count = sum(1 for v in motion.votes if v.vote == "ABSTAIN")

        passed = motion.yes_count > motion.no_count
        motion.status = "passed" if passed else "rejected"
        self.last_assembly_tick = current_tick

        enacted_effect = "Moción rechazada en asamblea."
        if passed:
            enacted_effect = self._enact_motion(motion, world_server, city_market, current_tick)
        motion.enacted_summary = enacted_effect

        self.motions_history.append(motion)
        if len(self.motions_history) > 60:
            self.motions_history = self.motions_history[-60:]

        # v2 Bloque 2 & 12: Registrar la deliberación legislativa con encadenamiento causal y percepciones divergentes
        if world_server is not None and hasattr(world_server, "world_history"):
            wh = world_server.world_history
            tpd = int(getattr(world_server.chronos, "ticks_per_day", 96))
            cause_types = (
                ["crime", "conflict"] if motion.motion_type == "GUILD_BOYCOTT"
                else ["economic_crisis", "crisis", "climate_disruption", "institution_change"]
            )
            auto_causes = wh.find_recent_events_by_type(
                cause_types, current_tick=current_tick, max_age_ticks=tpd * 14, limit=3
            ) if hasattr(wh, "find_recent_events_by_type") else []
            ev_law = wh.record_event(
                event_type="political_law",
                tick=current_tick,
                calendar_year=world_server.chronos.calendar_year,
                location_id="assembly",
                region="global",
                action_summary=(
                    f"Votación legislativa '{motion.title}' (propuesta por {motion.proposer_name}): "
                    f"{'APROBADA' if passed else 'RECHAZADA'} ({motion.yes_count} Sí / {motion.no_count} No / {motion.abstain_count} Abst.). {enacted_effect}"
                ),
                participants=[motion.proposer_name] + [v.voter_name for v in motion.votes],
                participant_roles={motion.proposer_name: "proposer"},
                preconditions={
                    "motion_type": motion.motion_type,
                    "treasury_silver": round(self.treasury_silver, 2),
                    "yes_count": motion.yes_count,
                    "no_count": motion.no_count,
                    "abstain_count": motion.abstain_count,
                },
                causes=auto_causes,
                sources=["assembly_record", "institutional_archive"],
                certainty=0.98,
                duration_ticks=4,
                metadata={"motion_id": motion.motion_id, "motion_type": motion.motion_type, "passed": passed},
            )
            # Percepciones divergentes activas cuando existe disenso o controversia política (PFC §10.4)
            dissenters = [v for v in motion.votes if (v.vote == "NO" if passed else v.vote == "YES")]
            if dissenters:
                d_fac = dissenters[0].faction_id
                d_fac_name = self.factions_catalog.get(d_fac, {}).get("name", d_fac)
                belief_txt = (
                    f"La facción '{d_fac_name}' sostiene que '{motion.title}' responde a intereses particulares de {motion.proposer_name} ({dissenters[0].rationale})."
                    if passed
                    else f"Los partidarios de '{d_fac_name}' denuncian que el rechazo de '{motion.title}' bloquea medidas urgentes para la comunidad."
                )
                wh.record_perception(
                    event_id=ev_law.event_id,
                    observer=d_fac_name,
                    belief_text=belief_txt,
                    tick=current_tick,
                    distortion_type="propaganda" if motion.motion_type in ("RAISE_TAXES", "GUILD_BOYCOTT", "EMERGENCY_SUBSIDY") else "interpretation",
                )

        # Registrar resultado en la memoria bi-temporal y diario de los votantes
        for ag in voter_agents:
            cortex = getattr(ag.memory, "cortex", None)
            if not cortex:
                continue
            if passed:
                world_subj = self.era_package.lexicon.get("world_name", "Aethelgard") if self.era_package else "Aethelgard"
                cortex.bi_temporal.assert_fact(
                    subject=world_subj,
                    predicate=f"ley_vigente:{motion.motion_type.lower()}",
                    object_value=f"{motion.title} ({enacted_effect})",
                    tick=current_tick,
                    source_type="direct_observation",
                    source_agent=motion.proposer_name,
                    confidence=0.96,
                    tags=["ley", "politica", "asamblea", motion.motion_type.lower()],
                )
            ev = cortex.record_event(
                event_text=(
                    f"Asamblea Comunal (T-{current_tick}): '{motion.title}' propuesta por {motion.proposer_name} "
                    f"resultó {'APROBADA' if passed else 'RECHAZADA'} ({motion.yes_count} Sí / {motion.no_count} No). {enacted_effect}"
                ),
                tick=current_tick,
                importance=0.78 if passed else 0.56,
                valence=+0.25 if passed else -0.05,
                entities=[ag.name, motion.proposer_name, "asamblea", "ley"],
                provenance="direct_experience",
                lazy_embed=(not passed),
            )
            if passed:
                ev.metadata["protected_landmark"] = True

        # Crear atractor narrativo dinámico temporal anunciando el resultado en el centro cívico del mundo activo
        if hasattr(world_server, "simulation") and hasattr(world_server.simulation, "narrative_fields"):
            nf = world_server.simulation.narrative_fields
            if hasattr(nf, "spawn_dynamic_attractor"):
                hub_biome = getattr(getattr(world_server, "topology", None), "hub_biome_id", None)
                hub_loc = next(
                    (l for l in world_server.locations.values() if l.region == hub_biome),
                    next(iter(world_server.locations.values()), None),
                )
                nf.spawn_dynamic_attractor(
                    attractor_id=f"attr_law_{motion.motion_id}",
                    title=f"Edicto de Asamblea: {motion.title}",
                    description=enacted_effect,
                    location_id=hub_loc.id if hub_loc else "plaza_valle",
                    location_name=hub_loc.name if hub_loc else "Centro Cívico",
                    thematic_tags=["ley", "comercio", "justicia", "asamblea"],
                    valence_impact=+0.30 if passed else -0.10,
                    intensity=0.82,
                    expires_at_tick=current_tick + 192,
                )

        return {
            "motion": asdict(motion),
            "passed": passed,
            "enacted_effect": enacted_effect,
            "policy_snapshot": self.get_policy_snapshot(),
        }

    def _enact_motion(self, motion: PoliticalMotion, world_server: Any,
                      city_market: Optional[Any], current_tick: int) -> str:
        mt = motion.motion_type
        if mt == "LOWER_TAXES":
            old = self.sales_tax_rate
            self.sales_tax_rate = round(max(0.02, old - 0.04), 3)
            self._record_policy_change("sales_tax_rate", old, self.sales_tax_rate, current_tick, motion.proposer_name, motion.motion_id, motion.title)
            return f"Tasa fiscal reducida del {int(old*100)}% al {int(self.sales_tax_rate*100)}%."

        if mt == "RAISE_TAXES":
            old = self.sales_tax_rate
            self.sales_tax_rate = round(min(0.22, old + 0.04), 3)
            self._record_policy_change("sales_tax_rate", old, self.sales_tax_rate, current_tick, motion.proposer_name, motion.motion_id, motion.title)
            return f"Tasa fiscal elevada del {int(old*100)}% al {int(self.sales_tax_rate*100)}%."

        if mt == "EMERGENCY_SUBSIDY":
            lbl = self._era_labels(city_market)
            old = self.flour_subsidy_active
            self.flour_subsidy_active = True
            self.flour_subsidy_until_tick = current_tick + (7 * lbl["tpd"])
            grant = min(self.treasury_silver, 20.0)
            self.treasury_silver = round(self.treasury_silver - grant, 2)
            self.total_subsidies_paid = round(self.total_subsidies_paid + grant, 2)
            if city_market is not None:
                for cid in lbl["staples"]:
                    c = city_market.get_commodity(cid)
                    if c:
                        c.total_stock = round(c.total_stock + 8.0, 2)
                        c.update_price_from_scarcity()
            self._record_policy_change("flour_subsidy_active", old, True, current_tick, motion.proposer_name, motion.motion_id, motion.title)
            return f"{lbl['subsidy_label']} activado 7 días (-{grant:.1f} {lbl['csym']} de tesorería, +8 uds de suministro)."

        if mt == "SOLIDARITY_PRICE_CAP":
            old = self.price_cap_multiplier
            self.price_cap_multiplier = 2.0
            self._record_policy_change("price_cap_multiplier", old, 2.0, current_tick, motion.proposer_name, motion.motion_id, motion.title)
            if city_market is not None:
                for c in city_market.commodities.values():
                    c.max_price = round(c.base_price * 2.0, 2)
                    c.update_price_from_scarcity()
            return "Tope solidario de precios fijado en 2.0x sobre el valor base."

        if mt == "COMMUNAL_BUILD_GRANT":
            plot_id = motion.target_entity
            plot = world_server.buildable_plots.get(plot_id) if plot_id else None
            if plot is None or plot.is_constructed:
                unbuilt = [p for p in world_server.buildable_plots.values() if not p.is_constructed]
                plot = unbuilt[0] if unbuilt else None
            if plot is not None and self.treasury_silver >= 35.0:
                self.treasury_silver = round(self.treasury_silver - 35.0, 2)
                self.total_communal_grants_paid = round(self.total_communal_grants_paid + 35.0, 2)
                b_res = world_server.contribute_to_buildable_plot(
                    plot.id, builder_name=f"Tesorería Comunal ({motion.proposer_name})",
                    wood=30, stone=25, building_name=f"Obra Comunal de {plot.name}"
                )
                return f"Subvención de 35 MP aplicada a '{plot.name}' (+30 madera, +25 piedra | progreso: {b_res.get('message', '')[:70]})."
            return "Subvención aprobada en principio, pendiente de solar disponible o fondos."

        if mt == "GUILD_BOYCOTT":
            target = (motion.target_entity or "Infractor").strip()
            self.boycotted_entities[target.lower()] = {
                "entity": target,
                "enacted_tick": current_tick,
                "proposed_by": motion.proposer_name,
                "motion_id": motion.motion_id,
                "reason": motion.description,
            }
            # Elevar sospecha ToM en todos los agentes hidratados miembros de gremios
            for ag in world_server.active_agents.values():
                if hasattr(ag.sheet, "tom"):
                    tm = ag.sheet.tom.get_or_create_model(target, default_intent="Boicoteado por decreto gremial")
                    tm.suspicion_level = min(1.0, max(tm.suspicion_level, 0.55))
            lbl = self._era_labels(city_market)
            return f"Embargo comercial oficial promulgado contra '{target}' en {lbl['world_name']}."

        return "Resolución registrada en actas."

    def get_policy_snapshot(self) -> Dict[str, Any]:
        faction_counts: Dict[str, int] = {fid: 0 for fid in self.factions_catalog}
        for fid in self.npc_factions.values():
            faction_counts[fid] = faction_counts.get(fid, 0) + 1

        return {
            "treasury_silver": round(self.treasury_silver, 2),
            "sales_tax_rate": self.sales_tax_rate,
            "caravan_tariff_rate": self.caravan_tariff_rate,
            "flour_subsidy_active": self.flour_subsidy_active,
            "flour_subsidy_until_tick": self.flour_subsidy_until_tick,
            "price_cap_multiplier": self.price_cap_multiplier,
            "boycotted_entities": list(self.boycotted_entities.values()),
            "total_tax_collected": round(self.total_tax_collected, 2),
            "total_subsidies_paid": round(self.total_subsidies_paid, 2),
            "total_communal_grants_paid": round(self.total_communal_grants_paid, 2),
            "factions": [
                {**meta, "members_count": faction_counts.get(fid, 0)}
                for fid, meta in self.factions_catalog.items()
            ],
            "policy_history_count": len(self.policy_history),
            "recent_policy_changes": [asdict(r) for r in self.policy_history[-10:]],
            "motions_count": len(self.motions_history),
            "recent_motions": [asdict(m) for m in self.motions_history[-8:]],
        }

    def to_dict(self) -> Dict[str, Any]:
        return {
            "treasury_silver": self.treasury_silver,
            "sales_tax_rate": self.sales_tax_rate,
            "caravan_tariff_rate": self.caravan_tariff_rate,
            "flour_subsidy_active": self.flour_subsidy_active,
            "flour_subsidy_until_tick": self.flour_subsidy_until_tick,
            "price_cap_multiplier": self.price_cap_multiplier,
            "boycotted_entities": self.boycotted_entities,
            "policy_history": [asdict(r) for r in self.policy_history],
            "motions_history": [asdict(m) for m in self.motions_history],
            "last_assembly_tick": self.last_assembly_tick,
            "total_tax_collected": self.total_tax_collected,
            "total_subsidies_paid": self.total_subsidies_paid,
            "total_communal_grants_paid": self.total_communal_grants_paid,
            "_motion_counter": self._motion_counter,
        }

    def load_dict(self, data: Dict[str, Any]):
        if not isinstance(data, dict):
            return
        self.treasury_silver = float(data.get("treasury_silver", 120.0))
        self.sales_tax_rate = float(data.get("sales_tax_rate", 0.08))
        self.caravan_tariff_rate = float(data.get("caravan_tariff_rate", 0.05))
        self.flour_subsidy_active = bool(data.get("flour_subsidy_active", False))
        self.flour_subsidy_until_tick = int(data.get("flour_subsidy_until_tick", -1))
        self.price_cap_multiplier = float(data.get("price_cap_multiplier", 3.5))
        self.boycotted_entities = dict(data.get("boycotted_entities", {}))
        self.last_assembly_tick = int(data.get("last_assembly_tick", -9999))
        self.total_tax_collected = float(data.get("total_tax_collected", 0.0))
        self.total_subsidies_paid = float(data.get("total_subsidies_paid", 0.0))
        self.total_communal_grants_paid = float(data.get("total_communal_grants_paid", 0.0))
        self._motion_counter = int(data.get("_motion_counter", 0))
        self.policy_history = [PolicyChangeRecord(**r) for r in data.get("policy_history", [])]
        self.motions_history = []
        for m in data.get("motions_history", []):
            votes = [VoteRecord(**v) for v in m.get("votes", [])]
            m_copy = {k: v for k, v in m.items() if k != "votes"}
            self.motions_history.append(PoliticalMotion(**m_copy, votes=votes))
