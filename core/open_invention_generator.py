"""
Generador Abierto de Descubrimiento Científico e Invención Evolutiva
(`core/open_invention_generator.py`) — Bloque 5.

Elimina cualquier lista cerrada o techo prefijado de tecnologías:
  1. `WorldNeedSensor`: detecta necesidades reales del mundo vivo (escasez en `CityResourceMarket`,
     temporales climáticos, brotes sanitarios, fallos previos en `ExperientialLearningEngine`,
     curiosidad/autorrealización y serendipia/accidentes de taller).
  2. `OpenMaterialSynthesizer`: combina dinámicamente 2–3 materiales del universo físico
     —incluyendo materiales emergentes descubiertos por generaciones anteriores (composición
     recursiva)— sometidos a compuerta cuantitativa de novedad y falsación de hipótesis competidoras.
  3. `OpenMachineGraphSynthesizer`: construye grafos composables de 1 a 3 mecanismos acoplando
     puertos tipados reales (`output_ports -> input_ports`), respetando anti-anacronismo energético
     (solo usa electricidad si la época ya la posee o si la sociedad inventó antes un generador),
     con iteración automática `v1 -> v2 -> v3`, obsolescencia competitiva e ítems nuevos en mercado.
  4. `OpenProcessInnovator`: descubre productos/ítems a partir de procesos físicos no térmicos
     (`fermentacion`, `hilado_textil`, `destilacion_refinado`, `riego_agricola`, `circuito_electrico`).
"""
from dataclasses import dataclass, field
from typing import Any, Dict, List, Optional, Set, Tuple
import random
import re


# Mapa canónico de compatibilidad entre puertos de salida y entrada (espejo de PhysicalWorldModel)
PORT_COMPAT_GRAPH: Dict[str, Set[str]] = {
    "contained_thermal": {"thermal"},
    "thermal_boost": {"thermal"},
    "thermal": {"thermal"},
    "mechanical": {"mechanical"},
    "hydraulic": {"hydraulic"},
    "electrical": {"electrical"},
    "fired_material": {"material"},
    "shaped_material": {"material"},
}

# Catálogo de dominios de problema derivados del mecanismo terminal (no recetas fijas)
_MECH_PROBLEM_DOMAIN: Dict[str, Tuple[str, str]] = {
    "horno_barro": ("coccion_alta_temperatura", "Cerámica Vitrificada"),
    "revestimiento_termico": ("aislamiento_refractario", "Bloque Refractario"),
    "fuelle_aire": ("combustion_forzada", "Fuelle de Alta Presión"),
    "rueda_hidraulica": ("traccion_hidraulica", "Módulo de Energía Fluvial"),
    "eje_engranaje": ("transmision_mecanica", "Tren de Engranajes"),
    "prensa_palanca": ("prensado_industrial", "Pieza Prensada"),
    "recipiente_destilacion": ("destilacion_remedios", "Extracto Destilado"),
    "turbina_generador": ("generacion_electrica", "Generador Electromecánico"),
    "horno_induccion": ("fundicion_electrica", "Aleación por Inducción"),
}


@dataclass
class NeedSignal:
    """Motivación concreta y verificable que empuja a un NPC a investigar o inventar."""
    pressure_type: str              # supply_shortage | climate_pressure | health_pressure | workshop_failure | curiosity | serendipity
    problem_domain: str
    description: str
    preferred_energy_types: List[str] = field(default_factory=list)
    preferred_processes: List[str] = field(default_factory=list)
    target_property: str = "thermal_resistance_c"
    urgency: float = 0.55


class WorldNeedSensor:
    """Inspecciona el estado real del mundo para derivar motivaciones científicas de abajo hacia arriba."""

    @staticmethod
    def detect_need(world_server: Any, npc_name: str, cur_tick: int, rng: random.Random) -> NeedSignal:
        npc = world_server.npcs.get(npc_name, {})
        loc = world_server.locations.get(npc.get("current_location", ""))
        biome = loc.region if loc else "valle"
        weather = world_server.chronos.biome_weathers.get(biome, "despejado")

        candidates: List[NeedSignal] = []

        # 1. Escasez real o inflación en CityResourceMarket
        market = getattr(world_server, "city_market", None)
        if market is not None and hasattr(market, "commodities"):
            scarce = [
                c for c in market.commodities.values()
                if c.total_stock < 10.0 or c.current_price > c.base_price * 1.35
            ]
            if scarce:
                pick = scarce[cur_tick % len(scarce)]
                candidates.append(NeedSignal(
                    pressure_type="supply_shortage",
                    problem_domain="prensado_industrial",
                    description=f"Escasez de '{pick.name}' en el mercado (stock={pick.total_stock:.1f}); urge elevar la productividad.",
                    preferred_energy_types=["hydraulic", "mechanical", "electrical"],
                    preferred_processes=["hilado_textil", "riego_agricola"],
                    target_property="hardness",
                    urgency=0.82,
                ))

        # 2. Presión climática real en el bioma del NPC
        if weather in ("tormenta", "nieve", "viento_fuerte", "ola_calor"):
            candidates.append(NeedSignal(
                pressure_type="climate_pressure",
                problem_domain="coccion_alta_temperatura",
                description=f"Temporal '{weather}' en '{biome}' exige materiales más resistentes al choque térmico y estructural.",
                preferred_energy_types=["thermal", "electrical"],
                preferred_processes=["destilacion_refinado"],
                target_property="thermal_resistance_c",
                urgency=0.78,
            ))

        # 3. Brote sanitario activo
        hj = getattr(world_server, "health_justice", None)
        if hj is not None:
            sick_cnt = sum(1 for a in hj.ailments.values() if a.status == "active")
            if sick_cnt >= 1:
                candidates.append(NeedSignal(
                    pressure_type="health_pressure",
                    problem_domain="destilacion_remedios",
                    description=f"Hay {sick_cnt} habitante(s) enfermos; se necesitan mejores métodos de destilación y fermentación.",
                    preferred_energy_types=["thermal"],
                    preferred_processes=["destilacion_refinado", "fermentacion"],
                    target_property="defect_rate",
                    urgency=0.80,
                ))

        # 4. Fallos recientes en memoria / ExpeL del agente hidratado
        ag = world_server.active_agents.get(npc_name)
        if ag and getattr(ag.memory, "cortex", None):
            has_fail = any(
                m.is_active and m.emotional_valence < -0.25 and ("fallo" in m.content.lower() or "roto" in m.content.lower() or "insolvencia" in m.content.lower())
                for m in list(ag.memory.cortex.items.values())[-25:]
            )
            if has_fail:
                candidates.append(NeedSignal(
                    pressure_type="workshop_failure",
                    problem_domain="transmision_mecanica",
                    description=f"{npc_name} busca corregir fallos y desgaste recurrentes detectados en su taller.",
                    preferred_energy_types=["hydraulic", "mechanical", "thermal"],
                    preferred_processes=["hilado_textil", "destilacion_refinado"],
                    target_property="hardness",
                    urgency=0.76,
                ))

        # 5. Curiosidad personal / serendipia de taller (siempre disponible para exploración abierta)
        role_low = (npc.get("role") or "").lower()
        serendipity = rng.random() < 0.30
        prop_pool = ["thermal_resistance_c", "hardness", "defect_rate"]
        chosen_prop = rng.choice(prop_pool)
        if any(k in role_low for k in ("botic", "curand", "médic", "medic", "alquim", "herbor", "biólog", "biolog")):
            dom, procs = "destilacion_remedios", ["destilacion_refinado", "fermentacion"]
        elif any(k in role_low for k in ("herrer", "miner", "forj", "alfar", "ceram", "ingenier", "físic", "fisic")):
            dom, procs = "coccion_alta_temperatura", ["destilacion_refinado", "circuito_electrico"]
        elif any(k in role_low for k in ("agric", "granj", "panad", "molin", "tejed", "sastr")):
            dom, procs = "prensado_industrial", ["riego_agricola", "hilado_textil", "fermentacion"]
        else:
            dom = rng.choice(["coccion_alta_temperatura", "prensado_industrial", "transmision_mecanica", "destilacion_remedios", "generacion_electrica"])
            procs = ["fermentacion", "hilado_textil", "destilacion_refinado", "riego_agricola"]

        candidates.append(NeedSignal(
            pressure_type="serendipity" if serendipity else "curiosity",
            problem_domain=dom,
            description=(
                f"Accidente fortuito en el obrador de {npc_name} revela una variación inesperada en {chosen_prop}."
                if serendipity else
                f"Iniciativa investigadora de {npc_name} ({npc.get('role', 'Especialista')}) para mejorar {dom}."
            ),
            preferred_energy_types=["thermal", "hydraulic", "mechanical", "electrical"],
            preferred_processes=procs,
            target_property=chosen_prop,
            urgency=0.62 if serendipity else 0.58,
        ))

        # Ponderar por urgencia con algo de diversidad estocástica para evitar monocultivo
        if len(candidates) == 1:
            return candidates[0]
        if rng.random() < 0.65:
            return max(candidates, key=lambda s: s.urgency)
        return rng.choice(candidates)


def _slugify(text: str, max_len: int = 28) -> str:
    s = re.sub(r"[^a-z0-9]+", "_", text.lower()).strip("_")
    return s[:max_len] or "compuesto"


def _allowed_energy_sources_for_world(world_server: Any, science_engine: Any) -> List[str]:
    """
    Evita anacronismos energéticos: una sociedad pre-eléctrica NO usa `red_electrica`
    hasta que su paquete de época la incluya O haya inventado previamente un generador eléctrico.
    """
    ep = getattr(world_server, "era_package", None)
    era_energies = set((ep.starting_technologies or {}).get("energy_sources", [])) if ep else set()
    has_electrical_era = any("electr" in e or "solar" in e or "bateria" in e for e in era_energies)
    invented_generator = any(
        t.maturity in ("validated", "reproducible", "industrializable", "diffused")
        and any(c.get("mechanism_id") == "turbina_generador" for c in t.components)
        for t in science_engine.technologies.values()
    )
    allowed: List[str] = []
    for eid, espec in science_engine.physics.energy_sources.items():
        if espec.energy_type == "electrical" and not (has_electrical_era or invented_generator):
            continue
        allowed.append(eid)
    return allowed or ["fuerza_humana", "lena_fuego"]


def _available_materials_for_world(world_server: Any, science_engine: Any) -> List[str]:
    """Devuelve materiales físicamente accesibles (base de época + TODOS los descubiertos emergentes)."""
    ep = getattr(world_server, "era_package", None)
    era_id = ep.era_id if ep else "aethelgard_medieval"
    high_tech_only = {"acero_inoxidable", "silicio_puro"}
    out = []
    for mid, mspec in science_engine.physics.materials.items():
        if mspec.is_emergent:
            out.append(mid)
        elif mid in high_tech_only and era_id in ("antiquity_100ce", "aethelgard_medieval"):
            continue
        else:
            out.append(mid)
    return out


class OpenMaterialSynthesizer:
    """
    Sintetiza combinaciones nuevas de materiales (incluyendo composición recursiva de materiales
    emergentes previos), refuta una hipótesis competidora errónea y aplica compuerta cuantitativa de novedad.
    """

    @staticmethod
    def _composition_distance(c1: Dict[str, float], c2: Dict[str, float]) -> float:
        keys = set(c1.keys()) | set(c2.keys())
        return sum(abs(float(c1.get(k, 0.0)) - float(c2.get(k, 0.0))) for k in keys)

    @classmethod
    def _is_novel_composition(cls, science_engine: Any, norm_comp: Dict[str, float]) -> bool:
        for m in science_engine.physics.materials.values():
            if m.composition and cls._composition_distance(m.composition, norm_comp) < 0.16:
                return False
        return True

    @classmethod
    def _choose_candidate_blend(cls, avail_mats: List[str], science_engine: Any,
                                need: NeedSignal, rng: random.Random) -> Tuple[Dict[str, float], float, str]:
        """Selecciona 2–3 materiales (con preferencia por sinergias físicas y materiales emergentes) y temperatura."""
        mats = science_engine.physics.materials
        emergent = [m for m in avail_mats if mats[m].is_emergent]

        # Dividir el pool por familias de propiedades físicas (sin nombres fijos!)
        minerals = [m for m in avail_mats if mats[m].conductivity <= 0.35 and mats[m].thermal_resistance_c >= 750.0]
        high_t_minerals = [m for m in minerals if mats[m].thermal_resistance_c >= 1100.0]
        metals = [m for m in avail_mats if mats[m].conductivity >= 0.50 and mats[m].density >= 6.5]
        carbons = [m for m in avail_mats if mats[m].thermal_resistance_c >= 1200.0 and mats[m].density <= 2.5]
        elastics = [m for m in avail_mats if mats[m].elasticity >= 0.55 and mats[m].thermal_resistance_c < 350.0]
        rigids = [m for m in avail_mats if mats[m].hardness >= 4.0 and mats[m].thermal_resistance_c >= 700.0]

        strategy_pool = []
        if high_t_minerals and len(minerals) >= 2:
            strategy_pool.append("ceramic_sinter")
        if len(metals) >= 2:
            strategy_pool.append("metallic_alloy")
        if carbons and rigids:
            strategy_pool.append("carbon_reinforce")
        if elastics and rigids:
            strategy_pool.append("cold_composite")
        if emergent and len(avail_mats) >= 2:
            strategy_pool.append("recursive_emergent")

        if need.target_property == "thermal_resistance_c" and "ceramic_sinter" in strategy_pool and rng.random() < 0.45:
            strat = "ceramic_sinter"
        elif need.target_property == "hardness" and "metallic_alloy" in strategy_pool and rng.random() < 0.45:
            strat = "metallic_alloy"
        else:
            strat = rng.choice(strategy_pool or ["ceramic_sinter"])

        if strat == "recursive_emergent" and emergent:
            e_pick = rng.choice(emergent)
            em_spec = mats[e_pick]
            if em_spec.conductivity >= 0.50 and len(metals) >= 2:
                other = rng.choice([m for m in metals if m != e_pick] or avail_mats)
                w1 = round(rng.uniform(0.55, 0.78), 2)
                return {e_pick: w1, other: round(1.0 - w1, 2)}, round(rng.uniform(920.0, 1180.0), 0), "hardness"
            if carbons and e_pick not in carbons:
                c_pick = rng.choice(carbons)
                w_c = round(rng.uniform(0.10, 0.28), 2)
                return {e_pick: round(1.0 - w_c, 2), c_pick: w_c}, round(rng.uniform(1020.0, 1260.0), 0), "thermal_resistance_c"
            other = rng.choice([m for m in minerals if m != e_pick] or avail_mats)
            w1 = round(rng.uniform(0.45, 0.68), 2)
            return {e_pick: w1, other: round(1.0 - w1, 2)}, round(rng.uniform(860.0, 1150.0), 0), "thermal_resistance_c"

        if strat == "ceramic_sinter":
            m1 = rng.choice(high_t_minerals)
            others = [m for m in minerals if m != m1]
            m2 = rng.choice(others)
            w1 = round(rng.uniform(0.32, 0.58), 2)
            w2 = round(1.0 - w1, 2)
            ratios = {m1: w1, m2: w2}
            if len(others) >= 2 and rng.random() < 0.55:
                m3 = rng.choice([m for m in others if m != m2])
                w3 = round(rng.uniform(0.10, 0.22), 2)
                w1 = round(rng.uniform(0.35, 0.50), 2)
                ratios = {m1: w1, m2: round(1.0 - w1 - w3, 2), m3: w3}
            return ratios, round(rng.uniform(820.0, 1120.0), 0), "thermal_resistance_c"

        if strat == "metallic_alloy":
            m1, m2 = rng.sample(metals, 2)
            w1 = round(rng.uniform(0.68, 0.90), 2)
            return {m1: w1, m2: round(1.0 - w1, 2)}, round(rng.uniform(880.0, 1180.0), 0), "hardness"

        if strat == "carbon_reinforce":
            h_pick = rng.choice(rigids)
            c_pick = rng.choice([c for c in carbons if c != h_pick] or carbons)
            w_c = round(rng.uniform(0.08, 0.24), 2)
            return {h_pick: round(1.0 - w_c, 2), c_pick: w_c}, round(rng.uniform(1040.0, 1260.0), 0), "hardness"

        # cold_composite
        e_pick = rng.choice(elastics)
        r_pick = rng.choice(rigids)
        w_e = round(rng.uniform(0.28, 0.52), 2)
        return {e_pick: w_e, r_pick: round(1.0 - w_e, 2)}, round(rng.uniform(120.0, 195.0), 0), "hardness"

    @classmethod
    def run_autonomous_material_discovery(cls, world_server: Any, lead_npc: str, loc_id: str,
                                          need: NeedSignal, tick: int, rng: random.Random,
                                          frame_fn: Optional[Any] = None,
                                          peer_npc: Optional[str] = None) -> Dict[str, Any]:
        """Ejecuta una investigación científica abierta con hipótesis competidora errónea + compuerta de novedad."""
        sci = world_server.science
        avail = _available_materials_for_world(world_server, sci)
        mats = sci.physics.materials

        # Buscar hasta 5 combinaciones novedosas
        chosen = None
        for _ in range(5):
            ratios, temp_c, prop = cls._choose_candidate_blend(avail, sci, need, rng)
            tot = sum(ratios.values())
            norm = {k: v / tot for k, v in ratios.items()}
            if cls._is_novel_composition(sci, norm):
                chosen = (ratios, temp_c, prop)
                break
        if chosen is None:
            return {"discovered": False, "reason": "sin_combinacion_novedosa_en_este_pulso"}

        ratios, temp_c, prop = chosen
        mat_names = " + ".join(mats[m].name for m in ratios)
        inv = sci.start_investigation(
            lead_npc=lead_npc,
            location_id=loc_id,
            observation=need.description,
            question=f"¿Combinar {mat_names} a {temp_c:.0f} °C mejora {prop} de forma reproducible?",
            tick=tick,
            world_server=world_server,
        )

        # Calcular línea base de ingredientes para compuerta cuantitativa de novedad y umbral realista
        tot_w = sum(ratios.values())
        norm = {k: v / tot_w for k, v in ratios.items()}
        base_avg_val = sum(getattr(mats[m], prop) * f for m, f in norm.items())
        base_max_val = max(getattr(mats[m], prop) for m in norm)
        base_min_defect = min(mats[m].defect_rate for m in norm)

        # 1. Hipótesis competidora errónea (siempre puesta a prueba para calibración real y falsación)
        organic_fail = next((m for m in avail if mats[m].thermal_resistance_c < 260.0), "madera_roble")
        host_mat = next(iter(ratios.keys()))
        wrong_vars = {"ratios": {host_mat: 0.58, organic_fail: 0.42}, "firing_temp_c": 900.0, "duration_ticks": 8}
        wrong_stmt = f"Añadir {mats[organic_fail].name} a {mats[host_mat].name} a 900 °C elevará {prop} por encima de {base_max_val * 1.15:.1f}."
        if frame_fn:
            wrong_stmt = frame_fn(world_server, "generate_competing_hypotheses", wrong_stmt)
        h_wrong = sci.propose_hypothesis(
            inv.investigation_id, lead_npc, wrong_stmt,
            prop, "threshold_gt", round(base_max_val * 1.15, 2),
            wrong_vars, tick=tick, initial_confidence=0.66, world_server=world_server,
        )
        sci.run_material_experiment(h_wrong.hypothesis_id, lead_npc, tick=tick, world_server=world_server)

        # 2. Hipótesis física candidata
        target_threshold = round(base_avg_val * 1.07, 2) if prop != "defect_rate" else round(base_min_defect * 0.90, 3)
        direction = "threshold_lt" if prop == "defect_rate" else "threshold_gt"
        cand_stmt = f"Procesar {mat_names} a {temp_c:.0f} °C mejora {prop} respecto a sus componentes base ({target_threshold})."
        if frame_fn:
            cand_stmt = frame_fn(world_server, "generate_competing_hypotheses", cand_stmt)
        h_cand = sci.propose_hypothesis(
            inv.investigation_id, lead_npc, cand_stmt,
            prop, direction, target_threshold,
            {"ratios": ratios, "firing_temp_c": temp_c, "duration_ticks": 8},
            tick=tick, initial_confidence=0.55, world_server=world_server,
        )
        trial = sci.run_material_experiment(h_cand.hypothesis_id, lead_npc, tick=tick, world_server=world_server)

        if not trial.passed or not trial.observed.get("valid"):
            return {"discovered": False, "trial_id": trial.trial_id, "reason": "experimento_refutado_por_fisica"}

        props = trial.observed["properties"]
        synergies = trial.observed.get("synergies_detected", [])
        # Compuerta cuantitativa de novedad: solo registrar si hay ganancia física genuina
        genuinely_improved = (
            props["thermal_resistance_c"] >= max(mats[m].thermal_resistance_c for m in norm) * 1.04
            or props["hardness"] >= max(mats[m].hardness for m in norm) * 1.06
            or props["defect_rate"] <= base_min_defect * 0.85
            or (len(synergies) >= 1 and (props["thermal_resistance_c"] >= sum(mats[m].thermal_resistance_c * f for m, f in norm.items()) + 85.0 or props["hardness"] >= sum(mats[m].hardness * f for m, f in norm.items()) + 0.65))
        )
        if not genuinely_improved:
            return {"discovered": False, "trial_id": trial.trial_id, "reason": "mejora_insuficiente_para_nuevo_material"}

        if peer_npc and peer_npc != lead_npc:
            sci.run_material_experiment(h_cand.hypothesis_id, peer_npc, tick=tick, world_server=world_server)

        # Nombre emergente limpio derivado del linaje elemental real (evita tartamudeo "Compuesto-Compuesto")
        def _trace_elemental_roots(mid: str, depth: int = 0, visited: Optional[set] = None) -> List[str]:
            seen = set() if visited is None else visited
            if mid in seen:
                return []
            seen.add(mid)
            spec = mats.get(mid)
            if not spec:
                return [mid.capitalize()]
            if not spec.is_emergent or depth >= 12 or not getattr(spec, "composition", None):
                token = spec.name.split()[0].strip(",.;:()").capitalize()
                return [token] if token else [mid.capitalize()]
            roots: List[str] = []
            for sub_id, _ratio in sorted(spec.composition.items(), key=lambda kv: kv[1], reverse=True):
                if sub_id in mats and sub_id not in seen:
                    roots.extend(_trace_elemental_roots(sub_id, depth + 1, seen))
            return roots or [mid.capitalize()]

        def _material_gen(mid: str, depth: int = 0, visited: Optional[set] = None) -> int:
            seen = set() if visited is None else visited
            if mid in seen:
                return 0
            seen.add(mid)
            spec = mats.get(mid)
            if not spec or not spec.is_emergent or depth >= 12 or not getattr(spec, "composition", None):
                return 0
            parent_gens = [_material_gen(sub_id, depth + 1, set(seen)) for sub_id in spec.composition if sub_id in mats and sub_id not in seen]
            return 1 + (max(parent_gens) if parent_gens else 0)

        max_parent_gen = max((_material_gen(m) for m in norm), default=0)
        is_recursive = any(mats[m].is_emergent for m in norm)
        gen_level = (max_parent_gen + 1) if is_recursive else 1

        if is_recursive:
            if props["thermal_resistance_c"] >= 1500:
                gen_tag = "Cerámica Ultrarrefractaria"
            elif props["conductivity"] >= 0.48:
                gen_tag = "Superaleación"
            elif props["elasticity"] >= 0.45:
                gen_tag = "Laminado Compuesto"
            else:
                gen_tag = "Matriz Sinterizada"
        else:
            gen_tag = (
                "Refractario" if props["thermal_resistance_c"] >= 1150 else
                ("Aleación" if props["conductivity"] >= 0.48 else "Compuesto")
            )

        ordered_roots: List[str] = []
        for m in norm.keys():
            for r in _trace_elemental_roots(m):
                if r not in ordered_roots:
                    ordered_roots.append(r)
        short_parts = ordered_roots[:3] if ordered_roots else [m.capitalize() for m in list(norm.keys())[:2]]
        emergent_idx = sum(1 for m in sci.physics.materials.values() if m.is_emergent) + 1
        gen_suffix = f" (Gen {gen_level})" if gen_level >= 2 else ""
        mat_name = f"{gen_tag} de {'-'.join(short_parts)}{gen_suffix} #{emergent_idx}"
        mat_id = f"mat_{_slugify('_'.join(short_parts[:2]), 18)}_{emergent_idx:03d}"

        reg = sci.register_discovered_material(
            investigation_id=inv.investigation_id,
            material_id=mat_id,
            name=mat_name,
            trial_id=trial.trial_id,
            discoverer_npc=lead_npc,
            tick=tick,
            world_server=world_server,
        )
        return {
            "discovered": bool(reg.get("success")),
            "material_id": mat_id,
            "material_name": mat_name,
            "investigation_id": inv.investigation_id,
            "synergies": synergies,
            "recursive": any(mats[m].is_emergent for m in norm),
        }


class OpenMachineGraphSynthesizer:
    """
    Genera dinámicamente grafos de máquinas de 1–3 componentes acoplando puertos tipados reales,
    iterando versiones `v1 -> v2 -> v3`, jubilando diseños inferiores y creando ítems en mercado.
    """

    @staticmethod
    def _tech_score(perf: Dict[str, Any]) -> float:
        return (
            float(perf.get("output_capacity", 0.0)) * 0.55
            + float(perf.get("net_efficiency", 0.0)) * 65.0
            + float(perf.get("max_operating_temp_c", 0.0)) * 0.035
            - float(perf.get("wear_rate", 0.1)) * 140.0
            - float(perf.get("manufacturing_cost", 20.0)) * 0.20
        )

    @staticmethod
    def _signature(energy_id: str, components: List[Dict[str, Any]]) -> Tuple[Any, ...]:
        comp_sig = tuple(sorted((c["mechanism_id"], c["material_id"]) for c in components))
        return (energy_id, comp_sig)

    @classmethod
    def synthesize_and_validate(cls, world_server: Any, inventor_npc: str, location_id: str,
                                need: NeedSignal, tick: int, rng: random.Random,
                                investigation_id: Optional[str] = None,
                                secret_guild_id: Optional[str] = None,
                                charge_resources: bool = False) -> Dict[str, Any]:
        sci = world_server.science
        phys = sci.physics
        allowed_energies = _allowed_energy_sources_for_world(world_server, sci)
        avail_mats = _available_materials_for_world(world_server, sci)
        emergent_mats = [m for m in avail_mats if phys.materials[m].is_emergent]

        existing_sigs = {
            cls._signature(t.inputs.get("energy_source", ""), t.components)
            for t in sci.technologies.values()
        }

        # Intentar hasta 6 topologías válidas por puertos tipados hasta encontrar una novedosa
        chosen_design = None
        for _ in range(6):
            pref_e = [e for e in allowed_energies if phys.energy_sources[e].energy_type in need.preferred_energy_types]
            energy_id = rng.choice(pref_e or allowed_energies)
            e_spec = phys.energy_sources[energy_id]

            # Mecanismos raíz que aceptan esta fuente de energía (con prerequisito realista para generación eléctrica)
            ep = getattr(world_server, "era_package", None)
            era_energies = set((ep.starting_technologies or {}).get("energy_sources", [])) if ep else set()
            has_elec_era = any("electr" in e or "solar" in e or "bateria" in e for e in era_energies)
            has_conductor_and_gears = (
                any(m.is_emergent and m.conductivity >= 0.65 for m in phys.materials.values())
                and any(
                    t.maturity in ("validated", "reproducible", "industrializable", "diffused")
                    and any(c.get("mechanism_id") in ("eje_engranaje", "rueda_hidraulica") for c in t.components)
                    for t in sci.technologies.values()
                )
            )
            invented_gen = any(
                t.maturity in ("validated", "reproducible", "industrializable", "diffused")
                and any(c.get("mechanism_id") == "turbina_generador" for c in t.components)
                for t in sci.technologies.values()
            )
            allow_generator = has_elec_era or has_conductor_and_gears
            allow_electric_load = has_elec_era or invented_gen

            root_mechs = [
                m for m in phys.mechanisms.values()
                if e_spec.energy_type in m.input_ports
                and (allow_generator or m.mechanism_id != "turbina_generador")
                and (allow_electric_load or m.mechanism_id != "horno_induccion")
            ]
            if not root_mechs:
                continue
            root = rng.choice(root_mechs)

            # Buscar posibles mecanismos acoplables aguas abajo por compatibilidad real de puertos
            downstream_options: List[Tuple[str, Any, str]] = []
            for out_p in root.output_ports:
                compat_ins = PORT_COMPAT_GRAPH.get(out_p, {out_p})
                for cand_m in phys.mechanisms.values():
                    if cand_m.mechanism_id == root.mechanism_id:
                        continue
                    if not allow_generator and cand_m.mechanism_id == "turbina_generador":
                        continue
                    if not allow_electric_load and cand_m.mechanism_id == "horno_induccion":
                        continue
                    for in_p in cand_m.input_ports:
                        if in_p in compat_ins:
                            downstream_options.append((out_p, cand_m, in_p))

            chain = [root]
            connections: List[Dict[str, str]] = []
            if downstream_options and rng.random() < 0.78:
                out_p, down_m, in_p = rng.choice(downstream_options)
                chain.append(down_m)
                connections.append({
                    "from_comp": "c0", "from_port": out_p,
                    "to_comp": "c1", "to_port": in_p,
                })

            # Seleccionar materiales apropiados (favoreciendo materiales emergentes descubiertos!)
            components: List[Dict[str, Any]] = []
            for idx, mech in enumerate(chain):
                if mech.mechanism_id in ("revestimiento_termico", "horno_barro", "horno_induccion"):
                    pool = sorted(avail_mats, key=lambda m: phys.materials[m].thermal_resistance_c, reverse=True)[:5]
                elif mech.mechanism_id in ("prensa_palanca", "eje_engranaje", "turbina_generador"):
                    pool = sorted(avail_mats, key=lambda m: phys.materials[m].hardness - phys.materials[m].brittleness * 3.0, reverse=True)[:5]
                else:
                    pool = avail_mats
                # Dar preferencia orgánica a materiales emergentes si encajan con el rango térmico
                em_fit = [m for m in emergent_mats if m in pool or phys.materials[m].thermal_resistance_c >= 650.0]
                if em_fit and rng.random() < 0.65:
                    mat_id = rng.choice(em_fit)
                else:
                    mat_id = rng.choice(pool or avail_mats)
                components.append({
                    "component_id": f"c{idx}",
                    "mechanism_id": mech.mechanism_id,
                    "material_id": mat_id,
                    "quantity": 2 if mech.mechanism_id == "revestimiento_termico" else 1,
                })

            sig = cls._signature(energy_id, components)
            if sig in existing_sigs:
                continue

            # Temperatura operativa acorde a la energía (con 15% de intentos ambiciosos que pueden fallar térmicamente!)
            if e_spec.energy_type == "thermal":
                max_safe = min(e_spec.max_temp_c, max(phys.materials[c["material_id"]].thermal_resistance_c for c in components))
                ambitious = 1.15 if rng.random() < 0.15 else rng.uniform(0.70, 0.92)
                op_temp = round(max(120.0, min(e_spec.max_temp_c * 0.96, max_safe * ambitious)), 0)
            elif e_spec.energy_type == "electrical":
                op_temp = round(rng.uniform(80.0, 420.0), 0)
            else:
                op_temp = round(rng.uniform(25.0, 75.0), 0)

            chosen_design = (energy_id, components, connections, op_temp, chain)
            break

        if chosen_design is None:
            return {"success": False, "reason": "sin_topologia_novedosa_en_este_pulso"}

        energy_id, components, connections, op_temp, chain = chosen_design
        terminal_mech = chain[-1]
        prob_domain, base_product = _MECH_PROBLEM_DOMAIN.get(
            terminal_mech.mechanism_id, (need.problem_domain, "Dispositivo Modular")
        )

        # Buscar la mejor tecnología validada previa en el mismo dominio para iteración v1 -> v2 -> v3
        prior_same_domain = [
            t for t in sci.technologies.values()
            if t.problem_solved == prob_domain
            and t.maturity in ("validated", "reproducible", "industrializable", "diffused")
        ]
        parent_id: Optional[str] = None
        best_prior = None
        if prior_same_domain:
            best_prior = max(prior_same_domain, key=lambda t: cls._tech_score(t.performance))
            parent_id = best_prior.tech_id

        primary_mat = phys.materials[components[-1]["material_id"]]
        mat_tag = primary_mat.name.split("#")[0].strip()
        ver_suffix = f" v{best_prior.version + 1}" if best_prior else ""
        tech_name = f"{terminal_mech.name} de {mat_tag}{ver_suffix}"
        prod_name = f"{base_product} ({mat_tag}){ver_suffix}"

        res = sci.propose_and_validate_invention(
            name=tech_name,
            description=(
                f"Invención autónoma ({need.pressure_type}) de {inventor_npc}: "
                f"{' -> '.join(m.name for m in chain)} con energía {phys.energy_sources[energy_id].name}."
            ),
            inventor_npc=inventor_npc,
            location_id=location_id,
            problem_solved=prob_domain,
            components=components,
            connections=connections,
            energy_source_id=energy_id,
            operating_temp_c=op_temp,
            outputs={"product_name": prod_name, "trigger_pressure": need.pressure_type},
            tick=tick,
            parent_tech_id=parent_id,
            investigation_id=investigation_id,
            secret_guild_id=secret_guild_id,
            world_server=world_server,
            charge_resources=charge_resources,
        )

        # Obsolescencia competitiva natural si la nueva iteración supera claramente a la versión anterior
        obsoleted_id = None
        if res.get("success") and best_prior is not None:
            new_score = cls._tech_score(res["technology"]["performance"])
            old_score = cls._tech_score(best_prior.performance)
            if new_score >= old_score * 1.10:
                new_tid = res["technology"]["tech_id"]
                sci.mark_technology_obsolete(
                    best_prior.tech_id,
                    reason=f"superada_por_iteracion_{new_tid}",
                    tick=tick,
                    superseded_by_tech_id=new_tid,
                    world_server=world_server,
                )
                obsoleted_id = best_prior.tech_id

        res["obsoleted_tech_id"] = obsoleted_id
        res["is_iteration"] = parent_id is not None
        res["trigger_pressure"] = need.pressure_type
        return res


class OpenProcessInnovator:
    """Descubre procesos físicos no térmicos y registra nuevos ítems comerciables derivados."""

    @classmethod
    def run_process_innovation(cls, world_server: Any, inventor_npc: str, location_id: str,
                               need: NeedSignal, tick: int, rng: random.Random) -> Dict[str, Any]:
        sci = world_server.science
        allowed_e = set(_allowed_energy_sources_for_world(world_server, sci))
        proc_specs = {
            "fermentacion": ({"agua": 5.0, "fibras_lino": 3.0}, None, 25.0, "Conserva Fermentada Artesanal", "recipiente_destilacion", "arcilla", "lena_fuego", 95.0),
            "hilado_textil": ({"fibras_lino": 7.0}, "corriente_fluvial" if "corriente_fluvial" in allowed_e else "fuerza_humana", 22.0, "Tejido Hilado Mecánico", "eje_engranaje", "madera_roble", "corriente_fluvial", 35.0),
            "destilacion_refinado": ({"agua": 6.0, "fibras_lino": 2.0}, "lena_fuego", 96.0, "Destilado Medicinal Concentrado", "recipiente_destilacion", "cobre", "lena_fuego", 115.0),
            "riego_agricola": ({"agua": 10.0}, "corriente_fluvial", 20.0, "Sistema de Irrigación Fluvial", "rueda_hidraulica", "madera_roble", "corriente_fluvial", 30.0),
            "circuito_electrico": ({"cobre": 2.0, "grafito": 1.0}, "red_electrica", 25.0, "Circuito Eléctrico Industrial", "horno_induccion", "cobre", "red_electrica", 240.0),
        }
        cand_procs = [p for p in (need.preferred_processes or list(proc_specs.keys())) if p in proc_specs]
        if "red_electrica" not in allowed_e:
            cand_procs = [p for p in cand_procs if p != "circuito_electrico"]
        if not cand_procs:
            cand_procs = ["fermentacion", "hilado_textil", "destilacion_refinado"]

        p_type = rng.choice(cand_procs)
        inputs, e_id, amb_t, prod_label, mech_id, mat_id, m_energy, op_t = proc_specs[p_type]
        ev = sci.physics.evaluate_process(p_type, inputs, energy_source_id=e_id, ambient_temp_c=amb_t, seed_tag=f"p_{tick}_{inventor_npc}")
        if not ev.get("valid"):
            return {"success": False, "process_type": p_type, "eval": ev}

        # Evitar repetir el mismo proceso exactamente igual si ya fue validado recientemente
        same_p = [t for t in sci.technologies.values() if t.problem_solved == f"proceso_{p_type}" and t.maturity != "obsolete"]
        if len(same_p) >= 2:
            return {"success": False, "reason": "proceso_ya_maduro"}

        parent_id = same_p[-1].tech_id if same_p else None
        ver = (same_p[-1].version + 1) if same_p else 1
        res = sci.propose_and_validate_invention(
            name=f"Proceso de {prod_label}" + (f" v{ver}" if ver > 1 else ""),
            description=f"Innovación de proceso '{p_type}' (rendimiento {ev['yield_ratio']}, residuo {ev.get('waste_type', 'minimo')}).",
            inventor_npc=inventor_npc,
            location_id=location_id,
            problem_solved=f"proceso_{p_type}",
            components=[{"component_id": "p0", "mechanism_id": mech_id, "material_id": mat_id, "quantity": 1}],
            connections=[],
            energy_source_id=m_energy,
            operating_temp_c=op_t,
            outputs={"product_name": f"{prod_label} v{ver}" if ver > 1 else prod_label, "process_eval": ev},
            tick=tick,
            parent_tech_id=parent_id,
            world_server=world_server,
        )
        res["process_type"] = p_type
        return res
