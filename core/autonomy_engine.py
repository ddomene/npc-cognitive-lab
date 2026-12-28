"""
Motor de Autonomía Orientada a Deseos, Metas y Utilidad (D2A + Humanoid Agents + GOAP + HTN) — Fase 4.
Sustituye las rutinas fijas por evaluación dinámica de 9 metas competitivas nacidas del propio NPC:
  1. REST_AT_HOME          — Fatiga física y ventana de reposo.
  2. WORK_CRAFT            — Necesidad económica, oficio y lecciones ExpeL (p. ej. acopio pre-temporal).
  3. SOCIALIZE_LEISURE     — Déficit social y sustento (comida/tertulia).
  4. SEEK_SHELTER          — Protección causal bajo temporal severo.
  5. INVESTIGATE_ATTRACTOR — Curiosidad + resonancia con atractores narrativos.
  6. EXECUTE_HTN_STEP      — Ejecución paso a paso de un plan jerárquico HTN activo.
  7. PURSUE_HOBBY          — Necesidad recreativa intrínseca ligada a la afición real del personaje.
  8. PURSUE_ASPIRATION     — Impulso de autorrealización ligado a psyche.dreams_and_hopes / existential_longing.
  9. STUDY_SELF_DIRECTED   — Hambre epistémica -> acudir autónomamente a leer un tratado no leído del mundo.

Incluye además aversión causal a destinos que activen rational_fears / irrational_phobias del personaje.
"""
from dataclasses import dataclass, field
from typing import Any, Dict, List, Optional, Set, Tuple
import zlib

from core.spatial_topology import SpatialTopologyNetwork
from core.world_books import select_book_for_npc


ATTRACTOR_LOCATION_MAP = {
    "attr_feria_oakhaven": "plaza_valle",
    "attr_puerta_cantera": "cantera_frente",
    "attr_asamblea_roble": "taberna_el_roble",
}

SEVERE_WEATHERS = {"tormenta", "nieve", "viento_fuerte"}

HOBBY_SPOT_KEYWORDS: List[Tuple[tuple, tuple]] = [
    (("botán", "botan", "hierb", "flor", "jardín", "jardin", "apicul", "natur"), ("santuario_arbol_antiguo", "huertos_hortalizas", "botica_bosque_hawthorne")),
    (("pesc", "río", "rio", "lago", "agua", "barc", "naveg", "mar"), ("lago_muelle", "embarcadero_puerto", "alberca_alquimica_lago")),
    (("músic", "music", "laúd", "laud", "cant", "baile", "naipes", "ajedrez", "poes", "teatr", "vino"), ("taberna_el_roble", "casa_meretrices", "plaza_valle")),
    (("lectur", "libr", "astron", "estrell", "estudi", "histori", "cartograf", "crónic", "cronic", "escrit"), ("academia_gramatica", "observatorio_astral_bosque", "templo_del_alba")),
    (("caza", "bosque", "sender", "camin", "paseo", "montañ", "montan", "halcón", "halcon"), ("sendero_robles_viejos", "mirador_del_aguila", "santuario_arbol_antiguo")),
    (("talla", "madera", "forja", "metal", "piedra", "pintur", "dibuj", "cerámic", "ceramic", "vidri", "cocin"), ("taller_carpinteria_valle", "herreria_valle", "plaza_mercaderes")),
]


@dataclass
class UtilityDecision:
    """Veredicto auditable del planificador de utilidad D2A + GOAP para un NPC en un tick."""
    npc_name: str
    selected_goal: str
    target_location_id: str
    utility_score: float
    rationale: str
    all_scores: Dict[str, float] = field(default_factory=dict)
    metadata: Dict[str, Any] = field(default_factory=dict)


class UtilityGOAPPlanner:
    """Evalúa utilidades competitivas nacidas de deseos intrínsecos, psique y experiencia."""

    _hobby_loc_cache: Dict[Tuple[str, str, str, int, bool, int], str] = {}
    _aspiration_loc_cache: Dict[Tuple[str, str, str, int], str] = {}
    _MAX_LOC_CACHE: int = 4096

    _OUTDOOR_LOC_MARKERS = (
        "plaza", "sendero", "mirador", "muelle", "embarcadero", "huerto", "huertos",
        "apiario", "alberca", "cantera_frente", "campo", "campos", "playa", "orilla",
        "bosque_claro", "calle", "puente", "paso_", "cumbre", "pradera", "bosque_aserradero",
        "puerto_fiordos",
    )
    _INDOOR_LOC_MARKERS = (
        "casa", "habitacion", "taberna", "posada", "tahona", "obrador", "taller",
        "herreria", "forja", "botica", "templo", "celda", "academia", "observatorio",
        "almacen", "cuartel", "lonja", "molino", "gremio", "oficina", "biblioteca",
        "laboratorio", "salon", "tienda", "bodega", "polvorin", "granja",
        "establo", "barracon", "comedor", "granero", "lagar", "cabana", "cabaña",
        "cofradia", "refugio", "varadero", "astillero", "mansion", "campamento",
        "palafito", "choza", "carbonera", "pozo_", "bazar", "pabellon", "cuadras",
        "fundicion", "camara", "cripta", "cala_", "nave_", "albergue", "picadero",
        "fortaleza", "pesqueria", "galeria",
    )

    @classmethod
    def is_indoor_location(cls, loc_id: str, locations_map: Optional[Dict[str, Any]] = None) -> bool:
        """Determina si una localización es un edificio cubierto apto como refugio climático local."""
        if not loc_id:
            return False
        lid = loc_id.lower()
        is_explicit_indoor = any(m in lid for m in cls._INDOOR_LOC_MARKERS)
        is_explicit_outdoor = any(m in lid for m in cls._OUTDOOR_LOC_MARKERS)
        if is_explicit_indoor:
            return True
        if is_explicit_outdoor:
            return False
        if locations_map and loc_id in locations_map:
            return getattr(locations_map[loc_id], "space_type", "public") in ("commercial", "private")
        return False

    @staticmethod
    def _weighted_deterministic_choice(candidates: List[str], weights: List[float], seed_str: str) -> str:
        """Selección ponderada 100 % determinista (sin mutar RNG global) a partir de hash estable."""
        if len(candidates) == 1:
            return candidates[0]
        total = sum(max(0.0, w) for w in weights)
        if total <= 0.0:
            return candidates[0]
        u = (zlib.crc32(seed_str.encode("utf-8")) & 0xFFFFFFFF) / 4294967296.0
        target = u * total
        acc = 0.0
        for cand, w in zip(candidates, weights):
            acc += max(0.0, w)
            if target <= acc:
                return cand
        return candidates[-1]

    @classmethod
    def resolve_hobby_location(cls, hobby: str, valid_location_ids: Set[str],
                               leisure_spot_id: str, residence_id: str,
                               hour: int = 12, npc_name: str = "", day: int = 0,
                               age: int = 30) -> str:
        is_night_venue = (hour >= 18 or hour < 4)
        day_bucket = int(day) % 7
        cache_key = (hobby or "", leisure_spot_id, residence_id, len(valid_location_ids), is_night_venue, day_bucket)
        # Cuando npc_name está presente, incluirlo en la selección para diversificar destinos entre habitantes
        if not npc_name:
            cached = cls._hobby_loc_cache.get(cache_key)
            if cached is not None and cached in valid_location_ids:
                return cached

        h_low = (hobby or "").lower()
        resolved = leisure_spot_id if leisure_spot_id in valid_location_ids else residence_id
        for kw_group, candidates in HOBBY_SPOT_KEYWORDS:
            if any(k in h_low for k in kw_group):
                valid_cands = [loc_id for loc_id in candidates if loc_id in valid_location_ids]
                if valid_cands:
                    weights: List[float] = []
                    for idx, loc_id in enumerate(valid_cands):
                        w = 1.0 if idx == 0 else 0.75
                        if loc_id == "casa_meretrices":
                            if age < 18:
                                w = 0.0
                            elif is_night_venue:
                                w = 1.65  # Salón nocturno abierto: atrae tráfico orgánico de noche
                            else:
                                w = 0.12  # De día las residentes descansan
                        elif is_night_venue and any(m in loc_id for m in ("plaza", "sendero", "mirador")):
                            w *= 0.35
                        weights.append(w)
                    resolved = cls._weighted_deterministic_choice(
                        valid_cands,
                        weights,
                        seed_str=f"hobby|{npc_name}|{hobby}|{day_bucket}|{int(is_night_venue)}",
                    )
                    break

        if not npc_name:
            if len(cls._hobby_loc_cache) >= cls._MAX_LOC_CACHE:
                cls._hobby_loc_cache.clear()
            cls._hobby_loc_cache[cache_key] = resolved
        return resolved

    @classmethod
    def resolve_aspiration_location(cls, dreams_text: str, workplace_id: str,
                                    valid_location_ids: Set[str], leisure_spot_id: str) -> str:
        cache_key = (dreams_text or "", workplace_id, leisure_spot_id, len(valid_location_ids))
        cached = cls._aspiration_loc_cache.get(cache_key)
        if cached is not None and cached in valid_location_ids:
            return cached

        d_low = (dreams_text or "").lower()
        resolved: Optional[str] = None
        if any(k in d_low for k in ("libertad", "explorar", "horizonte", "viaj", "mundo", "mar", "isla")):
            for c in ("embarcadero_puerto", "plaza_mercaderes", "mirador_del_aguila", "plaza_valle"):
                if c in valid_location_ids:
                    resolved = c
                    break
        if resolved is None and any(k in d_low for k in ("saber", "estudi", "erudit", "tratado", "conocimiento", "misterio", "puerta", "runa")):
            for c in ("academia_gramatica", "observatorio_astral_bosque", "mina_socavon_norte"):
                if c in valid_location_ids:
                    resolved = c
                    break
        if resolved is None and any(k in d_low for k in ("comunidad", "respet", "gremio", "alianza", "lider", "justicia")):
            for c in ("plaza_valle", "taberna_el_roble"):
                if c in valid_location_ids:
                    resolved = c
                    break
        if resolved is None:
            resolved = workplace_id if workplace_id in valid_location_ids else leisure_spot_id

        if len(cls._aspiration_loc_cache) >= cls._MAX_LOC_CACHE:
            cls._aspiration_loc_cache.clear()
        cls._aspiration_loc_cache[cache_key] = resolved
        return resolved

    @staticmethod
    def compute_phobia_penalty(agent_obj: Optional[Any], target_location_id: str,
                               biome_weather_id: str) -> Tuple[float, str]:
        """Penaliza destinos que disparen miedos racionales o fobias irracionales reales del NPC."""
        if agent_obj is None or not hasattr(agent_obj, "sheet") or not hasattr(agent_obj.sheet, "psyche"):
            return 0.0, ""
        psyche = agent_obj.sheet.psyche
        env_text = f"{target_location_id} {biome_weather_id}".lower()
        # Mapeo semántico de entornos con disparadores fóbicos
        env_cues = env_text
        if any(k in target_location_id for k in ("volcan", "forja", "fundicion", "ceniza", "horno")):
            env_cues += " fuego incendio calor lava"
        if any(k in target_location_id for k in ("mina", "socavon", "subterraneo", "galeria", "caverna")):
            env_cues += " derrumbe oscuridad encierro claustrofobia"
        if any(k in target_location_id for k in ("montana", "canon", "mirador", "atalaya")):
            env_cues += " alturas abismo caida tormenta"
        if any(k in target_location_id for k in ("lago", "pantano", "delta", "isla", "puerto")):
            env_cues += " agua ahogamiento niebla naufragio"

        max_pen = 0.0
        reason = ""
        for phobia in getattr(psyche, "irrational_phobias", []) or []:
            if isinstance(phobia, dict):
                triggers = phobia.get("triggers") or phobia.get("keywords") or []
                intensity = float(phobia.get("intensity", 0.5))
                p_name = phobia.get("name", "fobia")
            else:
                triggers = getattr(phobia, "keywords", None) or getattr(phobia, "triggers", None) or []
                intensity = float(getattr(phobia, "intensity", 0.5))
                p_name = getattr(phobia, "name", "fobia")
            if any(str(tr).lower() in env_cues for tr in triggers):
                pen = round(0.45 * intensity, 3)
                if pen > max_pen:
                    max_pen = pen
                    reason = f"evitación fóbica ({p_name})"
        return max_pen, reason

    @classmethod
    def choose_action(cls,
                      npc_dict: Dict[str, Any],
                      hour: int,
                      biome_weather_id: str,
                      leisure_spot_id: str,
                      refuge_spot_id: str,
                      valid_location_ids: Set[str],
                      agent_obj: Optional[Any] = None,
                      narrative_fields: Optional[Any] = None,
                      locations_map: Optional[Dict[str, Any]] = None,
                      current_day: int = 0) -> UtilityDecision:
        name = npc_dict.get("name", "Habitante")
        role = npc_dict.get("role", "Habitante")
        hobby = npc_dict.get("hobby", "Pasear al atardecer")
        res_id = npc_dict.get("residence_id", "plaza_valle")
        work_id = npc_dict.get("workplace_id", "plaza_valle")
        cur_loc = npc_dict.get("current_location", res_id)
        shift = npc_dict.get("shift_type", "diurnal")
        age = int(npc_dict.get("age", 30))

        dreams_text = ""
        read_titles: Set[str] = set()
        expel_caution_storm = False

        if agent_obj is not None:
            energy = agent_obj.drives.energy
            social_need = agent_obj.drives.social_need
            curiosity = agent_obj.drives.curiosity
            autonomy_drive = agent_obj.drives.autonomy_drive
            sustenance = getattr(agent_obj.drives, "sustenance", 0.75)
            recreation_need = getattr(agent_obj.drives, "recreation_need", 0.40)
            self_actualization = getattr(agent_obj.drives, "self_actualization", 0.45)
            epistemic_hunger = getattr(agent_obj.drives, "epistemic_hunger", 0.35)
            autonomy_unlocked = agent_obj.autonomy_unlocked
            silver_coins = agent_obj.sheet.inventory.silver_coins
            pleasure = agent_obj.sheet.emotions.current_pad.pleasure
            arousal = agent_obj.sheet.emotions.current_pad.arousal

            if hasattr(agent_obj.sheet, "psyche"):
                psy = agent_obj.sheet.psyche
                dreams_text = " ".join(getattr(psy, "dreams_and_hopes", []) or []) + " " + str(getattr(psy, "existential_longing", ""))
            cortex = getattr(agent_obj.memory, "cortex", None)
            if cortex:
                read_titles = {d.get("title", "") for d in getattr(cortex, "archival_documents", {}).values()}
                # Comprobar lecciones ExpeL aprendidas de la experiencia (p. ej. prudencia ante temporales)
                for f in cortex.bi_temporal.query_current_facts():
                    if f.predicate.startswith("leccion_experiencial") and any(k in f.object_value.lower() for k in ("temporal", "refugio", "tormenta", "acopi")):
                        expel_caution_storm = True
        else:
            pad = npc_dict.get("pad", {})
            pleasure = pad.get("pleasure", 0.2)
            arousal = pad.get("arousal", 0.3)
            is_rest_h = (22 <= hour or hour < 6) if shift == "diurnal" else (6 <= hour < 14)
            energy = 0.28 if is_rest_h else 0.72
            social_need = 0.35 if (13 <= hour < 15 or 19 <= hour < 22) else 0.65
            curiosity = 0.45
            autonomy_drive = 0.40
            sustenance = 0.40 if (12 <= hour <= 14 or 19 <= hour <= 21) else 0.78
            recreation_need = 0.62 if (17 <= hour <= 20) else 0.30
            self_actualization = 0.35
            epistemic_hunger = 0.25
            autonomy_unlocked = False
            silver_coins = 25.0
            dreams_text = str(npc_dict.get("existential_longing", ""))

        if shift == "nocturnal":
            in_rest_window = 6 <= hour < 14
            in_work_window = (hour >= 17 or hour < 6)
            in_social_window = 14 <= hour < 17
            in_hobby_window = 15 <= hour < 18
        else:
            in_rest_window = (hour >= 22 or hour < 6)
            in_work_window = (7 <= hour < 13) or (15 <= hour < 18)
            in_social_window = (13 <= hour < 15) or (19 <= hour < 22)
            in_hobby_window = (17 <= hour < 20)

        scores: Dict[str, float] = {}
        targets: Dict[str, str] = {}
        rationales: Dict[str, str] = {}
        meta_by_goal: Dict[str, Dict[str, Any]] = {}

        # 1. REST_AT_HOME: fatiga física + ventana de reposo
        fatigue = 1.0 - energy
        rest_score = (fatigue * 0.78) + (0.45 if in_rest_window else 0.04) + (0.10 if arousal < 0.25 else 0.0)
        scores["REST_AT_HOME"] = round(min(1.25, rest_score), 3)
        targets["REST_AT_HOME"] = res_id
        rationales["REST_AT_HOME"] = f"Energía={energy:.2f}, reposo={in_rest_window}"

        # 2. WORK_CRAFT: necesidad económica + jornada laboral
        economic_pressure = 0.35 if silver_coins < 15.0 else (0.15 if silver_coins < 35.0 else 0.05)
        work_score = (0.56 if in_work_window else 0.10) + economic_pressure + (0.14 * energy)
        if in_rest_window and energy < 0.45:
            work_score *= 0.35
        scores["WORK_CRAFT"] = round(work_score, 3)
        targets["WORK_CRAFT"] = work_id
        rationales["WORK_CRAFT"] = f"Jornada={in_work_window}, fondos={silver_coins:.1f}"

        # 3. SOCIALIZE_LEISURE: déficit social + hambre/sustento en posada, salón nocturno o plaza
        social_deficit = 1.0 - social_need
        hunger_pressure = max(0.0, 0.70 - sustenance) * 0.45
        soc_score = (social_deficit * 0.50) + hunger_pressure + (0.36 if in_social_window else 0.06)
        if in_rest_window:
            soc_score *= 0.25
        soc_target = leisure_spot_id if leisure_spot_id in valid_location_ids else res_id
        # En horario nocturno de Oakhaven, adultos del valle pueden rotar orgánicamente hacia casa_meretrices
        is_night_venue = (hour >= 18 or hour < 4)
        if (
            is_night_venue
            and age >= 18
            and leisure_spot_id == "taberna_el_roble"
            and "casa_meretrices" in valid_location_ids
            and work_id != "casa_meretrices"
        ):
            soc_target = cls._weighted_deterministic_choice(
                ["taberna_el_roble", "casa_meretrices"],
                [0.68, 0.32],
                seed_str=f"leisure|{name}|{int(current_day) % 7}|night",
            )
        scores["SOCIALIZE_LEISURE"] = round(soc_score, 3)
        targets["SOCIALIZE_LEISURE"] = soc_target
        rationales["SOCIALIZE_LEISURE"] = f"Déficit social={social_deficit:.2f}, sustento={sustenance:.2f}"

        # 4. SEEK_SHELTER: prioridad alta bajo temporal severo (reforzada por lecciones ExpeL)
        # Si el NPC ya dispone de edificio interior propio (hogar en descanso, taller/salón en turno, o sala interior actual),
        # se resguarda bajo su propio techo en lugar de salir a la tormenta hacia el refugio central del bioma.
        is_severe = biome_weather_id in SEVERE_WEATHERS
        shelter_score = (0.92 if is_severe else 0.02) + (0.14 if (is_severe and expel_caution_storm) else 0.0)
        if in_rest_window and is_severe:
            shelter_score = 0.78
        if in_rest_window and res_id in valid_location_ids and cls.is_indoor_location(res_id, locations_map):
            shelter_target = res_id
        elif in_work_window and work_id in valid_location_ids and cls.is_indoor_location(work_id, locations_map):
            shelter_target = work_id
        elif cur_loc in valid_location_ids and cls.is_indoor_location(cur_loc, locations_map):
            shelter_target = cur_loc
        elif res_id in valid_location_ids and cls.is_indoor_location(res_id, locations_map):
            shelter_target = res_id
        else:
            shelter_target = refuge_spot_id if refuge_spot_id in valid_location_ids else res_id
        scores["SEEK_SHELTER"] = round(shelter_score, 3)
        targets["SEEK_SHELTER"] = shelter_target
        rationales["SEEK_SHELTER"] = f"Clima='{biome_weather_id}' (refugio={shelter_target})" + (" + lección ExpeL" if (is_severe and expel_caution_storm) else "")

        # 5. INVESTIGATE_ATTRACTOR: curiosidad + resonancia narrativa
        attr_score = 0.04
        attr_target = leisure_spot_id
        attr_reason = "Sin atractor resonante"
        if agent_obj is not None and narrative_fields is not None:
            resonances = narrative_fields.evaluate_resonance(agent_obj)
            if resonances:
                top_attr = resonances[0]
                mapped_loc = top_attr.get("location_id") or ATTRACTOR_LOCATION_MAP.get(top_attr["attractor_id"], "plaza_valle")
                if mapped_loc in valid_location_ids:
                    attr_boost = 0.28 if autonomy_unlocked else 0.0
                    attr_score = (top_attr["resonance_score"] * 0.52) + (curiosity * 0.28) + (autonomy_drive * 0.14) + attr_boost
                    if in_rest_window and energy < 0.35:
                        attr_score *= 0.4
                    attr_target = mapped_loc
                    attr_reason = f"Atractor '{top_attr['title']}' (res={top_attr['resonance_score']:.2f})"
        scores["INVESTIGATE_ATTRACTOR"] = round(attr_score, 3)
        targets["INVESTIGATE_ATTRACTOR"] = attr_target
        rationales["INVESTIGATE_ATTRACTOR"] = attr_reason

        # 6. EXECUTE_HTN_STEP: plan jerárquico activo (solo si status == 'active')
        htn_score = 0.0
        htn_target = work_id
        htn_reason = "Sin acción HTN de desplazamiento"
        active_plan = getattr(agent_obj.sheet.planner, "active_plan", None) if agent_obj is not None else None
        if active_plan is not None and getattr(active_plan, "status", "active") == "active":
            next_act = active_plan.next_action()
            if next_act and next_act.target in valid_location_ids:
                htn_score = (0.78 if autonomy_unlocked else 0.56) + (0.14 * curiosity) + (0.12 * self_actualization)
                if in_rest_window or energy < 0.28 or is_severe:
                    htn_score *= 0.35
                htn_target = next_act.target
                htn_reason = f"HTN: {next_act.description}"
        scores["EXECUTE_HTN_STEP"] = round(htn_score, 3)
        targets["EXECUTE_HTN_STEP"] = htn_target
        rationales["EXECUTE_HTN_STEP"] = htn_reason

        # 7. PURSUE_HOBBY (D2A + Humanoid Agents): practicar su afición personal (ponderado por horario)
        hobby_target = cls.resolve_hobby_location(
            hobby, valid_location_ids, leisure_spot_id, res_id,
            hour=hour, npc_name=name, day=current_day, age=age,
        )
        mood_boost = 0.15 if pleasure < 0.10 else 0.0
        hobby_score = (recreation_need * 0.72) + (0.24 if in_hobby_window else 0.04) + mood_boost
        if in_rest_window or is_severe or energy < 0.25:
            hobby_score *= 0.25
        scores["PURSUE_HOBBY"] = round(hobby_score, 3)
        targets["PURSUE_HOBBY"] = hobby_target
        rationales["PURSUE_HOBBY"] = f"Afición '{hobby}' (recreación={recreation_need:.2f})"
        meta_by_goal["PURSUE_HOBBY"] = {"hobby": hobby}

        # 8. PURSUE_ASPIRATION (D2A): avanzar activamente hacia sueños y esperanzas personales
        asp_target = cls.resolve_aspiration_location(dreams_text, work_id, valid_location_ids, leisure_spot_id)
        asp_score = (self_actualization * 0.68) + (autonomy_drive * 0.18) + (0.18 if autonomy_unlocked else 0.0)
        if in_rest_window or energy < 0.30 or is_severe:
            asp_score *= 0.28
        scores["PURSUE_ASPIRATION"] = round(asp_score, 3)
        targets["PURSUE_ASPIRATION"] = asp_target
        asp_short = (dreams_text.strip()[:72] + "…") if len(dreams_text.strip()) > 72 else (dreams_text.strip() or f"superarse como {role}")
        rationales["PURSUE_ASPIRATION"] = f"Anhelo='{asp_short}' (autorrealización={self_actualization:.2f})"
        meta_by_goal["PURSUE_ASPIRATION"] = {"aspiration": asp_short}

        # 9. STUDY_SELF_DIRECTED (D2A + Voyager): decidir ir a leer un tratado técnico no leído
        study_score = 0.0
        study_target = "academia_gramatica" if "academia_gramatica" in valid_location_ids else res_id
        study_reason = "Sin tratados pendientes relevantes"
        study_book = None
        if agent_obj is not None:
            study_book = select_book_for_npc(
                npc_role=role, hobby=hobby, dreams_text=dreams_text,
                already_read_titles=read_titles, valid_location_ids=valid_location_ids
            )
            if study_book is not None:
                study_target = study_book.location_id
                study_score = (epistemic_hunger * 0.72) + (curiosity * 0.24) + (0.12 if autonomy_unlocked else 0.0)
                if in_rest_window or energy < 0.30 or is_severe:
                    study_score *= 0.25
                study_reason = f"Estudio autónomo: '{study_book.title}' (hambre epistémica={epistemic_hunger:.2f})"
                meta_by_goal["STUDY_SELF_DIRECTED"] = {"book_id": study_book.book_id, "book_title": study_book.title}
        scores["STUDY_SELF_DIRECTED"] = round(study_score, 3)
        targets["STUDY_SELF_DIRECTED"] = study_target
        rationales["STUDY_SELF_DIRECTED"] = study_reason

        # 10. RESEARCH_AND_INVENT (Bloque 5 — Autonomía inventiva abierta dirigida por curiosidad/necesidad)
        research_score = 0.0
        research_target = work_id
        research_reason = "Sin impulso científico activo"
        if agent_obj is not None and energy >= 0.42 and not in_rest_window:
            lab_candidates = ("laboratorio_campus", "modulo_laboratorio", "taller_soporte_vital", "academia_gramatica")
            role_low = role.lower()
            is_scholar_or_maker = any(
                k in role_low for k in ("herrer", "artes", "ingenier", "científ", "cientif", "físic", "fisic", "alquim", "botic", "médic", "medic", "erudit", "técnic", "tecnic", "maestr", "panad")
            )
            if is_scholar_or_maker and (curiosity >= 0.58 or self_actualization >= 0.65 or epistemic_hunger >= 0.62):
                for lc in lab_candidates:
                    if lc in valid_location_ids and any(k in role_low for k in ("científ", "cientif", "físic", "fisic", "erudit", "ingenier")):
                        research_target = lc
                        break
                research_score = (curiosity * 0.46) + (self_actualization * 0.30) + (epistemic_hunger * 0.22)
                if in_work_window:
                    research_score += 0.08
                if is_severe:
                    research_score *= 0.40
                research_reason = f"Investigación e invención abierta en '{research_target}' (curiosidad={curiosity:.2f})"
        scores["RESEARCH_AND_INVENT"] = round(research_score, 3)
        targets["RESEARCH_AND_INVENT"] = research_target
        rationales["RESEARCH_AND_INVENT"] = research_reason

        # Aplicar aversión causal por fobias/miedos irracionales solo si el agente hidratado declara fobias
        has_phobias = bool(
            agent_obj is not None
            and hasattr(agent_obj, "sheet")
            and hasattr(agent_obj.sheet, "psyche")
            and getattr(agent_obj.sheet.psyche, "irrational_phobias", None)
        )
        if has_phobias:
            for goal_key in scores:
                if goal_key in ("REST_AT_HOME", "SEEK_SHELTER"):
                    continue
                pen, pen_reason = cls.compute_phobia_penalty(agent_obj, targets[goal_key], biome_weather_id)
                if pen > 0:
                    scores[goal_key] = round(max(0.01, scores[goal_key] - pen), 3)
                    rationales[goal_key] += f" | -{pen:.2f} {pen_reason}"

        best_goal = max(scores, key=scores.__getitem__)
        return UtilityDecision(
            npc_name=name,
            selected_goal=best_goal,
            target_location_id=targets[best_goal],
            utility_score=scores[best_goal],
            rationale=rationales[best_goal],
            all_scores=scores,
            metadata=meta_by_goal.get(best_goal, {}),
        )

    @classmethod
    def compute_cog_lod_distance(cls, npc_loc_id: str, npc_biome: str,
                                 player_loc_id: str, player_biome: str,
                                 topology: Optional[Any] = None) -> float:
        """Distancia cognitiva virtual para CognitiveLODManager (Tier 1 <=30m, Tier 2 <=100m, Tier 3 >100m)."""
        if npc_loc_id == player_loc_id:
            return 5.0
        if npc_biome == player_biome:
            return 22.0
        topo = topology if topology is not None else SpatialTopologyNetwork
        if npc_biome in topo.get_adjacent_biomes(player_biome):
            return 65.0
        return 180.0
