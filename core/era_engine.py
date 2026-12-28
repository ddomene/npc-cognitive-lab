"""
Motor Multiépoca: Separación Universal entre Motor, Paquete de Época (`EraPackage`),
Escenario (`Scenario`) y Migraciones Versionadas (`MigrationRecord`) — v2 Bloque 1.

Inspirado en los principios de diseño del Documento Conceptual
*Motor para cualquier época e historia emergente entre generaciones* (Parte I, §§1–8):
  - Motor universal: lógica de agentes, memoria, necesidades, relaciones, decisiones,
    gobernanza racional, aprendizaje y envejecimiento sin referencias rígidas a una sola época.
  - Paquete de época (`EraPackage`): reglas históricas, instituciones, monedas, profesiones,
    tecnologías disponibles al inicio, canales de comunicación/movilidad, normas sociales y léxico.
  - Escenario (`Scenario`): mapa, biomas, recursos, población inicial, modo (`independent` o `continuous`).
  - Compatibilidad y migración: permite cargar mundos independientes (Antigüedad 100 d. C.,
    Aethelgard Medieval 1200, Contemporáneo 2026) o migrar un mundo en evolución continua
    a otra época sin borrar NPCs, familias, relaciones ni historia registrada.
"""
from dataclasses import dataclass, field, asdict, fields as dc_fields
from typing import Any, Dict, List, Optional, Tuple
import copy
import json
import os
import time

from core.world_catalog import LocationSpace, BuildablePlot
from core.world_loader import WORLDS_DIR, discover_world_ids, list_worlds_summary, load_world_package

ENGINE_VERSION = "2.0.0"
SCHEMA_VERSION = 2

ERAS_DIR = os.path.join(
    os.path.dirname(os.path.dirname(os.path.abspath(__file__))),
    "eras",
)


@dataclass
class CurrencySpec:
    """Unidad económica de intercambio propia de una época."""
    name: str = "Monedas de Plata"
    symbol: str = "MP"
    unit_label: str = "plata"
    exchange_scale_vs_silver: float = 1.0


@dataclass
class CalendarSpec:
    """Convenciones temporales configurables por época."""
    ticks_per_day: int = 96
    days_per_year: int = 365
    start_year: int = 1200
    year_suffix: str = "d. C."
    era_label: str = "Plena Edad Media"


@dataclass
class BiomeSpec:
    """Definición declarativa de un bioma/distrito dentro de un escenario."""
    id: str
    name: str
    short_name: str
    icon: str
    coords_2d: Dict[str, int]
    color: str
    description: str
    refuge_location_id: str
    refuge_name: str
    terrain_type: str = "valle"
    leisure_location_id: Optional[str] = None
    climate_weights: Dict[str, int] = field(default_factory=lambda: {
        "despejado": 35, "parcial_nublado": 30, "nublado": 15, "lluvia_suave": 15, "tormenta": 5
    })
    neighbors: List[str] = field(default_factory=list)
    bioma: str = ""
    temperature_offset: float = 0.0
    initial_weather: str = "despejado"

    @classmethod
    def from_dict(cls, data: Dict[str, Any]) -> "BiomeSpec":
        valid = {f.name for f in dc_fields(cls)}
        filtered = {k: copy.deepcopy(v) for k, v in data.items() if k in valid}
        if "coords_2d" not in filtered or not isinstance(filtered["coords_2d"], dict):
            filtered["coords_2d"] = {"x": 450, "y": 320}
        filtered.setdefault("short_name", filtered.get("name", filtered.get("id", "Bioma")))
        filtered.setdefault("icon", "🗺️")
        filtered.setdefault("color", "#10b981")
        filtered.setdefault("description", "")
        filtered.setdefault("refuge_location_id", "")
        filtered.setdefault("refuge_name", filtered.get("name", ""))
        return cls(**filtered)


@dataclass
class EraPackage:
    """
    Paquete operativo completo de una época histórica, alternativa o futurista.
    Define qué instituciones, facciones, monedas, tecnologías base y convenciones existen.
    """
    era_id: str
    version: str
    name: str
    description: str
    currency: CurrencySpec
    calendar: CalendarSpec
    factions: Dict[str, Dict[str, Any]]
    institutions: List[Dict[str, Any]]
    professions: List[Dict[str, Any]]
    starting_technologies: Dict[str, Any]
    communication_mobility: Dict[str, Any]
    social_norms: Dict[str, Any]
    lexicon: Dict[str, Any]
    environmental_risks: Dict[str, Any]
    compatible_transitions: Dict[str, Dict[str, Any]] = field(default_factory=dict)
    economy_config: Dict[str, Any] = field(default_factory=dict)

    def to_dict(self) -> Dict[str, Any]:
        return asdict(self)

    @classmethod
    def from_dict(cls, data: Dict[str, Any]) -> "EraPackage":
        d = copy.deepcopy(data)
        d["currency"] = CurrencySpec(**d["currency"]) if isinstance(d.get("currency"), dict) else d["currency"]
        d["calendar"] = CalendarSpec(**d["calendar"]) if isinstance(d.get("calendar"), dict) else d["calendar"]
        valid = {f.name for f in dc_fields(cls)}
        return cls(**{k: v for k, v in d.items() if k in valid})

    def assign_faction_for_role(self, role: str, biome_id: str = "") -> str:
        """Asigna de forma determinista una facción declarada en este EraPackage según oficio/bioma."""
        r_low = (role or "").lower()
        b_low = (biome_id or "").lower()
        default_fid = next(iter(self.factions.keys()))

        # 1. Coincidencia por role_keywords declarados en cada facción
        for fid, fmeta in self.factions.items():
            kws = fmeta.get("role_keywords", [])
            if kws and any(k.lower() in r_low for k in kws):
                return fid

        # 2. Coincidencia por biomas preferentes (respetando exclusiones si existen)
        for fid, fmeta in self.factions.items():
            b_defs = [b.lower() for b in fmeta.get("biome_defaults", [])]
            b_excl = [e.lower() for e in fmeta.get("biome_exclude_role_keywords", [])]
            if b_defs and b_low in b_defs and not any(ex in r_low for ex in b_excl):
                return fid

        # 3. Facción marcada como default o primera del catálogo
        for fid, fmeta in self.factions.items():
            if fmeta.get("is_default"):
                return fid
        return default_fid

    def format_currency(self, amount: float) -> str:
        return f"{amount:g} {self.currency.symbol}"

    def get_lexicon_term(self, key: str, default: str = "") -> str:
        return str((self.lexicon or {}).get(key) or default)

    def get_communication_profile(self) -> Dict[str, Any]:
        """Perfil operativo de comunicación para difusión social y noticias (PDF 2 §§3–4)."""
        cm = self.communication_mobility or {}
        channels = [str(c).lower() for c in cm.get("channels", ["oral"])]
        speed = float(cm.get("diffusion_speed_multiplier", 1.0))
        has_quantum_or_digital = any(k in c for c in channels for k in ("digital", "cuantic", "orbital", "internet", "red_"))
        has_print = any(k in c for c in channels for k in ("prensa", "imprenta", "publicacion"))
        cross_region = has_quantum_or_digital or has_print
        fidelity = 0.96 if has_quantum_or_digital else (0.88 if has_print else 0.78)
        return {
            "channels": channels,
            "speed_multiplier": speed,
            "cross_region_enabled": cross_region,
            "max_hops_per_pulse": 4 if has_quantum_or_digital else (2 if has_print else 1),
            "fidelity": fidelity,
        }

    def get_travel_profile(self) -> Dict[str, Any]:
        """Perfil operativo de movilidad por época (velocidad, coste y resistencia climática)."""
        cm = self.communication_mobility or {}
        modes = [str(m).lower() for m in cm.get("modes", ["a_pie"])]
        has_orbital = any(k in m for m in modes for k in ("lanzadera", "maglev", "capsula", "orbital"))
        has_motor = any(k in m for m in modes for k in ("metro", "electrico", "ferrocarril", "vehiculo", "buque"))
        has_animal_sail = any(k in m for m in modes for k in ("caballo", "carreta", "barco", "galera", "calzada"))
        if has_orbital:
            return {"modes": modes, "speed_multiplier": 6.0, "cost_factor": 0.35, "weather_resilience": 0.90}
        if has_motor:
            return {"modes": modes, "speed_multiplier": 3.0, "cost_factor": 0.55, "weather_resilience": 0.75}
        if has_animal_sail:
            return {"modes": modes, "speed_multiplier": 1.2, "cost_factor": 1.0, "weather_resilience": 0.25}
        return {"modes": modes, "speed_multiplier": 1.0, "cost_factor": 1.2, "weather_resilience": 0.10}


@dataclass
class Scenario:
    """Condiciones iniciales concretas de un mundo simulado (mapa, población, modalidad)."""
    scenario_id: str
    era_id: str
    name: str
    description: str
    mode: str = "independent"            # "independent" | "closed_era" | "continuous" | "continuous_evolution"
    start_year: Optional[int] = None
    seed: int = 42
    demography_mode: str = "lab"         # "lab" | "realistic"
    use_default_aethelgard_catalog: bool = False
    society_id: Optional[str] = None
    hub_biome_id: Optional[str] = None
    biomes: Dict[str, BiomeSpec] = field(default_factory=dict)
    passes: List[Dict[str, Any]] = field(default_factory=list)
    locations: List[Dict[str, Any]] = field(default_factory=list)
    plots: List[Dict[str, Any]] = field(default_factory=list)
    npcs: List[Dict[str, Any]] = field(default_factory=list)
    initial_events: List[Dict[str, Any]] = field(default_factory=list)

    def to_dict(self) -> Dict[str, Any]:
        return asdict(self)

    @classmethod
    def from_dict(cls, data: Dict[str, Any]) -> "Scenario":
        d = copy.deepcopy(data)
        raw_biomes = d.get("biomes", {})
        if isinstance(raw_biomes, list):
            biomes_dict = {
                b["id"]: (b if isinstance(b, BiomeSpec) else BiomeSpec.from_dict(b))
                for b in raw_biomes
                if (isinstance(b, BiomeSpec) or (isinstance(b, dict) and b.get("id")))
            }
        else:
            biomes_dict = {
                bid: (b if isinstance(b, BiomeSpec) else BiomeSpec.from_dict(b))
                for bid, b in (raw_biomes or {}).items()
            }
        d["biomes"] = biomes_dict
        if not d.get("hub_biome_id") and biomes_dict:
            d["hub_biome_id"] = next(iter(biomes_dict.keys()))
        valid = {f.name for f in dc_fields(cls)}
        filtered = {k: v for k, v in d.items() if k in valid}
        return cls(**filtered)


@dataclass
class MigrationRecord:
    """Registro auditable de migración entre versiones del motor o paquetes de época."""
    migration_id: str
    from_engine_version: str
    to_engine_version: str
    from_era_id: str
    to_era_id: str
    applied_tick: int
    applied_at: float = field(default_factory=time.time)
    changes: List[str] = field(default_factory=list)
    compatibility_mode: str = "automatic"   # "automatic" | "transition_rule" | "schema_upgrade"
    reversible: bool = True

    def to_dict(self) -> Dict[str, Any]:
        return asdict(self)


def _build_aethelgard_medieval_era() -> EraPackage:
    """Paquete de época canónico #1: Aethelgard Medieval (Año 1200, 100 % retrocompatible con v40)."""
    return EraPackage(
        era_id="aethelgard_medieval",
        version="1.0.0",
        name="Aethelgard — Plena Edad Media Gremial",
        description="Sociedad preindustrial multi-bioma con gremios artesanales, cámara mercantil, guardia comarcal y círculo erudito.",
        currency=CurrencySpec(name="Monedas de Plata", symbol="MP", unit_label="plata", exchange_scale_vs_silver=1.0),
        calendar=CalendarSpec(ticks_per_day=96, days_per_year=365, start_year=1200, year_suffix="d. C.", era_label="Edad Media Gremial"),
        factions={
            "gremio_artesanos": {
                "id": "gremio_artesanos",
                "name": "Gremio de Artesanos y Obradores del Valle",
                "icon": "🔨",
                "priorities": ["precios_justos", "impuestos_bajos", "subsidio_escasez", "obras_comunales"],
                "preferred_tax_max": 0.10,
                "role_keywords": [],
                "is_default": True,
            },
            "camara_mercantil": {
                "id": "camara_mercantil",
                "name": "Cámara Mercantil y Aduanas de Bahiagris",
                "icon": "⚖️",
                "priorities": ["libre_precio", "tesoreria_solida", "aranceles", "contratos"],
                "preferred_tax_max": 0.16,
                "role_keywords": ["tasador", "aduan", "banquer", "mercader", "comerc", "notari", "marin", "naveg", "flet", "barquer", "cambist", "prestam"],
                "biome_defaults": ["costa", "isla", "fiordos"],
                "biome_exclude_role_keywords": ["pesc", "panad"],
            },
            "guardia_comarcal": {
                "id": "guardia_comarcal",
                "name": "Guardia Comarcal y Patrulla de Pasos",
                "icon": "🛡️",
                "priorities": ["orden", "tesoreria_solida", "boicot_estafadores", "obras_comunales"],
                "preferred_tax_max": 0.15,
                "role_keywords": ["guardia", "sargento", "capitán", "capitan", "rondador", "centinela", "vigía", "vigia", "patrull", "explor", "cazad", "milici"],
            },
            "circulo_erudito": {
                "id": "circulo_erudito",
                "name": "Círculo Erudito y Sacerdotal del Alba",
                "icon": "📜",
                "priorities": ["solidaridad", "subsidio_escasez", "libertad", "obras_comunales"],
                "preferred_tax_max": 0.12,
                "role_keywords": ["erudit", "cronist", "maestro de letras", "maestra de", "escuela", "sacerd", "curand", "botic", "herbor", "alquim", "sanad", "astrón", "astron", "bibliotec", "archiv", "agente libre", "despierto", "filósof", "sabio", "académ", "academ", "estudios"],
            },
        },
        institutions=[
            {"id": "inst_gremio_obradores", "name": "Gremio de Obradores de Oakhaven", "kind": "guild", "location_id": "plaza_valle"},
            {"id": "inst_academia_valle", "name": "Academia de Gramática y Tratados", "kind": "school", "location_id": "academia_gramatica"},
            {"id": "inst_archivo_templo", "name": "Archivo del Templo del Alba", "kind": "archive", "location_id": "templo_del_alba"},
            {"id": "inst_camara_bahiagris", "name": "Cámara Mercantil de Bahiagris", "kind": "chamber", "location_id": "almacenes_aduaneros"},
        ],
        professions=[
            {"id": "panadero", "name": "Maestro Panadero", "base_income": 10.0},
            {"id": "herrero", "name": "Herrero Forjador", "base_income": 10.0},
            {"id": "boticaria", "name": "Boticaria / Herbolaria", "base_income": 9.0},
            {"id": "posadera", "name": "Posadera y Tabernera Mayor", "base_income": 9.0},
            {"id": "tasador", "name": "Tasador y Gerente de Aduanas", "base_income": 14.0},
        ],
        starting_technologies={
            "materials": ["arcilla", "madera_roble", "piedra_granito", "cobre", "hierro", "carbon_vegetal", "arena_silice", "agua", "cal", "fibras_lino"],
            "energy_sources": ["lena_fuego", "fuerza_humana", "corriente_fluvial", "viento_velas"],
            "mechanisms": ["palanca", "eje_rueda", "polea", "horno_barro", "fuelle_manual", "molino_piedra"],
            "processes": ["cortar", "moler", "cocer_horno", "fundir_baja_temp", "fermentar", "tejer", "mezclar"],
        },
        communication_mobility={
            "channels": ["oral", "mensajero_a_pie", "correo_a_caballo", "pergamino_manuscrito"],
            "modes": ["a_pie", "carreta", "caballo", "goleta_costera"],
            "diffusion_speed_multiplier": 1.0,
        },
        social_norms={
            "property_regime": "talleres_gremiales_y_tierras_comunales",
            "governance_form": "asamblea_comunal_gremial",
            "apprenticeship_required": True,
            "inheritance_regime": "primogeniture",
        },
        lexicon={
            "world_name": "Aethelgard",
            "settlement_name": "Oakhaven",
            "assembly_label": "Asamblea Comunal",
            "courtesy_titles": ["Maese", "Doña", "Don", "Madame"],
            "document_medium": "pergamino",
        },
        environmental_risks={
            "severe_weathers": ["tormenta", "nieve", "viento_fuerte"],
            "endemic_ailments": ["fiebre_pantano", "agotamiento_invernal", "herida_taller"],
        },
        economy_config={
            "staple_commodity_ids": ["harina", "trigo"],
            "subsidy_label": "Subsidio Comunal de Harina y Grano",
            "tariff_label": "Arancel de Caravanas",
            "base_commodities": [
                {"id": "trigo", "name": "Sacos de Trigo de Tierras Altas", "base_price": 8.0, "total_stock": 50.0, "daily_consumption": 12.0, "origin_biome": "granja"},
                {"id": "harina", "name": "Harina Blanca de Fuerza", "base_price": 15.0, "total_stock": 30.0, "daily_consumption": 10.0, "origin_biome": "granja"},
                {"id": "madera_roble", "name": "Leña Seca de Roble de Sombraverde", "base_price": 10.0, "total_stock": 40.0, "daily_consumption": 8.0, "origin_biome": "bosque"},
                {"id": "herramientas_hierro", "name": "Herramientas de Forja y Corte", "base_price": 45.0, "total_stock": 15.0, "daily_consumption": 2.0, "origin_biome": "cantera"},
                {"id": "cebada_malta", "name": "Cebada Malteada y Lúpulo del Valle", "base_price": 12.0, "total_stock": 25.0, "daily_consumption": 6.0, "origin_biome": "costa"},
            ],
        },
        compatible_transitions={
            "contemporary_2026": {
                "mode": "transition_rule",
                "requires_conditions": ["technical_capacity", "economic_capacity", "institutional_capacity", "diffusion_reach"],
                "faction_map": {
                    "gremio_artesanos": "sindicato_tecnico",
                    "camara_mercantil": "camara_empresarial",
                    "guardia_comarcal": "ayuntamiento_civico",
                    "circulo_erudito": "consorcio_academico",
                },
            },
        },
    )


def _build_antiquity_100ce_era() -> EraPackage:
    """Paquete de época #2: Antigüedad Clásica Mediterránea (Año 100 d. C., Denarios)."""
    return EraPackage(
        era_id="antiquity_100ce",
        version="1.0.0",
        name="Mare Internum — Antigüedad Clásica (100 d. C.)",
        description="Polis portuaria mediterránea con senado patricio, colegios artesanales de cerámica y bronce, navieros marítimos y escuela filosófica.",
        currency=CurrencySpec(name="Denarios", symbol="DN", unit_label="denarios", exchange_scale_vs_silver=1.0),
        calendar=CalendarSpec(ticks_per_day=96, days_per_year=365, start_year=100, year_suffix="d. C.", era_label="Antigüedad Clásica"),
        factions={
            "colegio_artesanos": {
                "id": "colegio_artesanos",
                "name": "Collegium de Alfareros y Fundidores",
                "icon": "🏺",
                "priorities": ["precios_justos", "impuestos_bajos", "subsidio_escasez", "obras_comunales"],
                "preferred_tax_max": 0.10,
                "role_keywords": ["alfarer", "bronc", "canter", "panader", "tejedor", "olivar", "campesin", "carpinter"],
                "is_default": True,
            },
            "mercaderes_maritimos": {
                "id": "mercaderes_maritimos",
                "name": "Consorcio de Navieros y Ánforas",
                "icon": "⛵",
                "priorities": ["libre_precio", "tesoreria_solida", "aranceles", "contratos"],
                "preferred_tax_max": 0.15,
                "role_keywords": ["navier", "mercader", "cambist", "aduan", "estibador", "armador"],
                "biome_defaults": ["puerto_antiguo"],
            },
            "senado_patricio": {
                "id": "senado_patricio",
                "name": "Senado Local y Cohorte Urbana",
                "icon": "🏛️",
                "priorities": ["orden", "tesoreria_solida", "boicot_estafadores", "obras_comunales"],
                "preferred_tax_max": 0.16,
                "role_keywords": ["senador", "magistrad", "edil", "legion", "centuri", "vigil"],
            },
            "escuela_filosofica": {
                "id": "escuela_filosofica",
                "name": "Pórtico Filosófico y Biblioteca de Papiros",
                "icon": "📜",
                "priorities": ["solidaridad", "subsidio_escasez", "libertad", "obras_comunales"],
                "preferred_tax_max": 0.12,
                "role_keywords": ["filósof", "filosof", "médic", "medic", "bibliotec", "escrib", "retóric", "retoric", "astrón", "astron"],
            },
        },
        institutions=[
            {"id": "inst_biblioteca_papiros", "name": "Biblioteca de Papiros del Pórtico", "kind": "archive", "location_id": "biblioteca_papiros"},
            {"id": "inst_collegium_alfareros", "name": "Collegium de Alfareros del Foro", "kind": "guild", "location_id": "taller_anforas"},
            {"id": "inst_curia_senado", "name": "Curia del Senado de Ostia Nova", "kind": "council", "location_id": "curia_foro"},
        ],
        professions=[
            {"id": "alfarero", "name": "Maestro Alfarero de Ánforas", "base_income": 9.0},
            {"id": "fundidor_bronce", "name": "Fundidor de Bronce", "base_income": 11.0},
            {"id": "naviero", "name": "Naviero del Mare Internum", "base_income": 14.0},
            {"id": "filosofo", "name": "Filósofo Natural y Escriba", "base_income": 8.0},
            {"id": "medico", "name": "Médico Galénico", "base_income": 10.0},
        ],
        starting_technologies={
            "materials": ["arcilla", "arena_silice", "piedra_caliza", "marmol", "cobre", "estano", "madera_cedro", "agua", "cal", "papiro"],
            "energy_sources": ["lena_fuego", "fuerza_humana", "traccion_animal", "viento_velas"],
            "mechanisms": ["palanca", "torno_alfarero", "polea", "horno_barro", "tornillo_hidraulico"],
            "processes": ["moldear", "cocer_horno", "fundir_baja_temp", "prensar_aceite", "tallar_piedra", "mezclar"],
        },
        communication_mobility={
            "channels": ["oral", "heraldo_foro", "rollo_papiro", "correo_maritimo"],
            "modes": ["a_pie", "carro_bueyes", "trirreme_mercante"],
            "diffusion_speed_multiplier": 0.85,
        },
        social_norms={
            "property_regime": "patrimonio_familiar_y_colegios",
            "governance_form": "senado_y_asamblea_civica",
            "apprenticeship_required": True,
            "inheritance_regime": "equal_split",
        },
        lexicon={
            "world_name": "Ostia Nova",
            "settlement_name": "Foro de Ostia Nova",
            "assembly_label": "Asamblea de la Curia",
            "courtesy_titles": ["Dominus", "Domina", "Magister"],
            "document_medium": "rollo de papiro",
        },
        environmental_risks={
            "severe_weathers": ["tormenta", "viento_fuerte", "ola_calor"],
            "endemic_ailments": ["fiebre_veraniega", "agotamiento_maritimo"],
        },
        economy_config={
            "staple_commodity_ids": ["grano_mediterraneo", "aceite_oliva"],
            "subsidy_label": "Annona — Subsidio Cívico de Grano y Aceite",
            "tariff_label": "Portorium Marítimo",
            "base_commodities": [
                {"id": "grano_mediterraneo", "name": "Ánforas de Trigo y Escanda", "base_price": 9.0, "total_stock": 48.0, "daily_consumption": 10.0, "origin_biome": "campos_olivo"},
                {"id": "aceite_oliva", "name": "Aceite de Oliva Prensado", "base_price": 14.0, "total_stock": 32.0, "daily_consumption": 7.0, "origin_biome": "campos_olivo"},
                {"id": "anforas_ceramica", "name": "Ánforas y Arcilla Refractaria", "base_price": 11.0, "total_stock": 36.0, "daily_consumption": 6.0, "origin_biome": "foro_ciudad"},
                {"id": "lingotes_bronce", "name": "Lingotes de Bronce y Mármol", "base_price": 38.0, "total_stock": 18.0, "daily_consumption": 2.5, "origin_biome": "cantera_marmol"},
                {"id": "sal_marina", "name": "Salazones y Sal Marina del Mare Internum", "base_price": 12.0, "total_stock": 28.0, "daily_consumption": 5.0, "origin_biome": "puerto_antiguo"},
            ],
        },
        compatible_transitions={
            "aethelgard_medieval": {
                "mode": "automatic",
                "requires_conditions": ["technical_capacity", "institutional_capacity"],
                "faction_map": {
                    "colegio_artesanos": "gremio_artesanos",
                    "mercaderes_maritimos": "camara_mercantil",
                    "senado_patricio": "guardia_comarcal",
                    "escuela_filosofica": "circulo_erudito",
                },
            },
            "contemporary_2026": {
                "mode": "transition_rule",
                "requires_conditions": ["technical_capacity", "economic_capacity", "institutional_capacity", "diffusion_reach"],
                "faction_map": {
                    "colegio_artesanos": "sindicato_tecnico",
                    "mercaderes_maritimos": "camara_empresarial",
                    "senado_patricio": "ayuntamiento_civico",
                    "escuela_filosofica": "consorcio_academico",
                },
            },
        },
    )


def _build_contemporary_2026_era() -> EraPackage:
    """Paquete de época #3: Sociedad Contemporánea (Año 2026, Euros)."""
    return EraPackage(
        era_id="contemporary_2026",
        version="1.0.0",
        name="Metrópolis Nova — Era Contemporánea (2026)",
        description="Ciudad tecnológicamente avanzada con ayuntamiento democrático, sindicato técnico, cámara empresarial y consorcio académico.",
        currency=CurrencySpec(name="Euros", symbol="EUR", unit_label="euros", exchange_scale_vs_silver=10.0),
        calendar=CalendarSpec(ticks_per_day=96, days_per_year=365, start_year=2026, year_suffix="", era_label="Era Contemporánea"),
        factions={
            "sindicato_tecnico": {
                "id": "sindicato_tecnico",
                "name": "Sindicato de Técnicos y Trabajadores Urbanos",
                "icon": "🔧",
                "priorities": ["precios_justos", "impuestos_bajos", "subsidio_escasez", "obras_comunales"],
                "preferred_tax_max": 0.12,
                "role_keywords": ["técnic", "tecnic", "operari", "sindical", "electric", "mecánic", "mecanic", "enfermer", "conductor"],
                "is_default": True,
            },
            "camara_empresarial": {
                "id": "camara_empresarial",
                "name": "Cámara Empresarial y Logística Portuaria",
                "icon": "📈",
                "priorities": ["libre_precio", "tesoreria_solida", "aranceles", "contratos"],
                "preferred_tax_max": 0.16,
                "role_keywords": ["emprendedor", "empresari", "financier", "logístic", "logistic", "gerente", "inversor", "comercial"],
                "biome_defaults": ["puerto_logistico"],
            },
            "ayuntamiento_civico": {
                "id": "ayuntamiento_civico",
                "name": "Ayuntamiento Cívico y Protección Civil",
                "icon": "🏙️",
                "priorities": ["orden", "tesoreria_solida", "boicot_estafadores", "obras_comunales"],
                "preferred_tax_max": 0.18,
                "role_keywords": ["concejal", "alcald", "inspector", "polic", "protección", "proteccion", "urbanist", "arquitect"],
            },
            "consorcio_academico": {
                "id": "consorcio_academico",
                "name": "Consorcio Universitario y Laboratorios Abiertos",
                "icon": "🔬",
                "priorities": ["solidaridad", "subsidio_escasez", "libertad", "obras_comunales"],
                "preferred_tax_max": 0.14,
                "role_keywords": ["investigador", "científic", "cientific", "ingenier", "médic", "medic", "periodist", "profesor", "datos"],
            },
        },
        institutions=[
            {"id": "inst_campus_lab", "name": "Laboratorio Abierto del Campus", "kind": "research_center", "location_id": "laboratorio_campus"},
            {"id": "inst_hemeroteca_digital", "name": "Archivo y Hemeroteca Cívica", "kind": "archive", "location_id": "biblioteca_civica"},
            {"id": "inst_ayuntamiento", "name": "Ayuntamiento de Metrópolis Nova", "kind": "council", "location_id": "ayuntamiento_central"},
        ],
        professions=[
            {"id": "ingeniera_materiales", "name": "Ingeniera de Materiales", "base_income": 15.0},
            {"id": "medica_clinica", "name": "Médica de Atención Primaria", "base_income": 14.0},
            {"id": "tecnico_energetico", "name": "Técnico de Redes Eléctricas", "base_income": 12.0},
            {"id": "periodista", "name": "Periodista de Investigación", "base_income": 11.0},
            {"id": "gerente_logistica", "name": "Gerente de Logística Portuaria", "base_income": 16.0},
        ],
        starting_technologies={
            "materials": ["acero_inoxidable", "silicio_puro", "cobre", "polimero_compuesto", "litio", "vidrio_borosilicato", "arcilla", "arena_silice", "agua", "grafito"],
            "energy_sources": ["red_electrica", "panel_solar", "bateria_litio", "turbina_hidraulica"],
            "mechanisms": ["motor_electrico", "microcontrolador", "sensor_termico", "prensa_hidraulica", "horno_induccion", "engranaje_precision"],
            "processes": ["mecanizar_cnc", "sinterizar", "ensamblar_circuito", "destilar_fraccionado", "analizar_espectro", "mezclar"],
        },
        communication_mobility={
            "channels": ["oral", "red_digital", "prensa_local", "publicacion_cientifica_abierta"],
            "modes": ["metro_urbano", "vehiculo_electrico", "ferrocarril", "buque_portacontenedores"],
            "diffusion_speed_multiplier": 2.4,
        },
        social_norms={
            "property_regime": "propiedad_privada_y_servicios_publicos",
            "governance_form": "consejo_municipal_abierto",
            "apprenticeship_required": False,
            "inheritance_regime": "equal_split",
        },
        lexicon={
            "world_name": "Metrópolis Nova",
            "settlement_name": "Distrito Central",
            "assembly_label": "Pleno Municipal",
            "courtesy_titles": ["Dra.", "Dr.", "Ing.", "Sr.", "Sra."],
            "document_medium": "repositorio digital",
        },
        environmental_risks={
            "severe_weathers": ["tormenta", "ola_calor", "viento_fuerte"],
            "endemic_ailments": ["gripe_estacional", "estres_termico_urbano"],
        },
        economy_config={
            "staple_commodity_ids": ["alimentos_frescos", "energia_electrica"],
            "subsidy_label": "Bono Municipal de Energía y Alimentos",
            "tariff_label": "Tasa Logística Portuaria",
            "base_commodities": [
                {"id": "alimentos_frescos", "name": "Cesta de Alimentos Frescos", "base_price": 12.0, "total_stock": 55.0, "daily_consumption": 11.0, "origin_biome": "distrito_central"},
                {"id": "energia_electrica", "name": "Bloques de Energía Eléctrica Renovable", "base_price": 16.0, "total_stock": 45.0, "daily_consumption": 10.0, "origin_biome": "parque_industrial"},
                {"id": "componentes_silicio", "name": "Módulos de Silicio y Sensores", "base_price": 42.0, "total_stock": 22.0, "daily_consumption": 3.0, "origin_biome": "campus_cientifico"},
                {"id": "acero_estructural", "name": "Acero Inoxidable y Polímeros", "base_price": 28.0, "total_stock": 30.0, "daily_consumption": 5.0, "origin_biome": "parque_industrial"},
                {"id": "suministros_logisticos", "name": "Contenedores de Suministro Intermodal", "base_price": 20.0, "total_stock": 35.0, "daily_consumption": 6.0, "origin_biome": "puerto_logistico"},
            ],
        },
        compatible_transitions={
            "future_2500": {
                "mode": "transition_rule",
                "requires_conditions": ["technical_capacity", "economic_capacity", "institutional_capacity", "diffusion_reach"],
                "faction_map": {
                    "sindicato_tecnico": "cuerpo_ingenieria_orbital",
                    "camara_empresarial": "consorcio_suministros_solares",
                    "ayuntamiento_civico": "asamblea_estacion_helios",
                    "consorcio_academico": "instituto_ciencia_abierta",
                },
            },
        },
    )


def _build_future_2500_era() -> EraPackage:
    """Paquete de época #4: Hábitat Orbital y Biodomos (Año 2500, Créditos Solares — PDF 2 §4.1)."""
    return EraPackage(
        era_id="future_2500",
        version="1.0.0",
        name="Estación Helios — Era Orbital (2500)",
        description="Hábitat cívico-científico de 2500 con microrredes de fusión, biodomos hidropónicos y redes cuánticas.",
        currency=CurrencySpec(name="Créditos Solares", symbol="CS", unit_label="créditos", exchange_scale_vs_silver=50.0),
        calendar=CalendarSpec(ticks_per_day=96, days_per_year=365, start_year=2500, year_suffix="E.O.", era_label="Era Orbital"),
        factions={
            "cuerpo_ingenieria_orbital": {
                "id": "cuerpo_ingenieria_orbital",
                "name": "Cuerpo de Ingeniería de Soporte Vital y Fusión",
                "icon": "⚙️",
                "priorities": ["precios_justos", "impuestos_bajos", "subsidio_escasez", "obras_comunales"],
                "preferred_tax_max": 0.12,
                "role_keywords": ["ingenier", "soporte", "fusión", "fusion", "técnic", "tecnic", "hidropón", "hidropon", "reactor"],
                "is_default": True,
            },
            "consorcio_suministros_solares": {
                "id": "consorcio_suministros_solares",
                "name": "Consorcio de Rutas y Suministros Solares",
                "icon": "🛰️",
                "priorities": ["libre_precio", "tesoreria_solida", "aranceles", "contratos"],
                "preferred_tax_max": 0.16,
                "role_keywords": ["piloto", "logístic", "logistic", "comerc", "minero", "asteroide", "suministro"],
                "biome_defaults": ["muelle_orbital"],
            },
            "asamblea_estacion_helios": {
                "id": "asamblea_estacion_helios",
                "name": "Asamblea Cívica y Seguridad de Estación Helios",
                "icon": "🌐",
                "priorities": ["orden", "tesoreria_solida", "boicot_estafadores", "obras_comunales"],
                "preferred_tax_max": 0.18,
                "role_keywords": ["delegad", "comandant", "seguridad", "mediador", "coordinador", "protección"],
            },
            "instituto_ciencia_abierta": {
                "id": "instituto_ciencia_abierta",
                "name": "Instituto de Ciencia Abierta y Bioética",
                "icon": "🧬",
                "priorities": ["solidaridad", "subsidio_escasez", "libertad", "obras_comunales"],
                "preferred_tax_max": 0.14,
                "role_keywords": ["científ", "cientif", "físic", "fisic", "biólog", "biolog", "médic", "medic", "archiv", "historiad"],
            },
        },
        institutions=[
            {"id": "inst_lab_fusion", "name": "Laboratorio de Materiales y Fusión Helios", "kind": "research_center", "location_id": "modulo_laboratorio"},
            {"id": "inst_archivo_cuantico", "name": "Archivo Histórico Cuántico", "kind": "archive", "location_id": "agora_biodomo"},
            {"id": "inst_asamblea_helios", "name": "Asamblea Cívica de Estación Helios", "kind": "council", "location_id": "agora_biodomo"},
        ],
        professions=[
            {"id": "ingeniera_fusion", "name": "Ingeniera de Soporte Vital y Fusión", "base_income": 25.0},
            {"id": "biologa_biodomo", "name": "Bióloga de Biodomos Hidropónicos", "base_income": 22.0},
            {"id": "piloto_logistica", "name": "Piloto de Lanzadera Logística", "base_income": 24.0},
            {"id": "archivista_cuantica", "name": "Archivista Histórica Cuántica", "base_income": 20.0},
        ],
        starting_technologies={
            "materials": ["acero_inoxidable", "silicio_puro", "grafito", "cobre", "arena_silice", "agua"],
            "energy_sources": ["red_electrica", "corriente_fluvial"],
            "mechanisms": ["horno_induccion", "turbina_generador", "revestimiento_termico", "eje_engranaje"],
            "processes": ["sinterizar", "ensamblar_circuito", "destilar_fraccionado", "analizar_espectro"],
        },
        communication_mobility={
            "channels": ["oral", "red_cuantica_estacion", "repositorio_abierto_orbital"],
            "modes": ["capsula_maglev", "lanzadera_orbital"],
            "diffusion_speed_multiplier": 4.0,
        },
        social_norms={
            "property_regime": "bienes_comunes_y_licencias_abiertas",
            "governance_form": "asamblea_participativa_digital",
            "apprenticeship_required": False,
            "inheritance_regime": "communal_trust",
        },
        lexicon={
            "world_name": "Estación Helios",
            "settlement_name": "Anillo Biodomo Alfa",
            "assembly_label": "Asamblea de Estación",
            "social_hub_label": "Ágora del Biodomo",
            "guild_label": "cuerpo técnico",
            "courtesy_titles": ["Dra.", "Dr.", "Ing.", "Cdte."],
            "document_medium": "registro cuántico inmutable",
        },
        environmental_risks={
            "severe_weathers": ["tormenta", "ola_calor", "viento_fuerte"],
            "endemic_ailments": ["fatiga_microgravedad", "estres_termico_domo"],
        },
        economy_config={
            "staple_commodity_ids": ["raciones_hidroponicas", "agua_reciclada"],
            "subsidy_label": "Reserva Pública de Soporte Vital e Hidroponía",
            "tariff_label": "Tasa de Atraque Orbital",
            "base_commodities": [
                {"id": "raciones_hidroponicas", "name": "Raciones Proteicas del Biodomo", "base_price": 14.0, "total_stock": 50.0, "daily_consumption": 9.0, "origin_biome": "anillo_biodomo"},
                {"id": "agua_reciclada", "name": "Reserva de Agua Purificada", "base_price": 10.0, "total_stock": 60.0, "daily_consumption": 10.0, "origin_biome": "anillo_biodomo"},
                {"id": "celdas_fusion", "name": "Celdas de Microrred de Fusión", "base_price": 52.0, "total_stock": 20.0, "daily_consumption": 3.0, "origin_biome": "sector_ciencia"},
                {"id": "regolito_refinado", "name": "Regolito y Silicio Orbital", "base_price": 32.0, "total_stock": 26.0, "daily_consumption": 4.0, "origin_biome": "muelle_orbital"},
                {"id": "aleaciones_orbitales", "name": "Compuestos Térmicos de Estación", "base_price": 40.0, "total_stock": 18.0, "daily_consumption": 2.5, "origin_biome": "sector_ciencia"},
            ],
        },
        compatible_transitions={},
    )


def _load_scenario_from_world_pack(world_id: str, worlds_dir: str = WORLDS_DIR) -> Scenario:
    """Construye un `Scenario` completo desde un paquete declarativo en `worlds/<world_id>/`."""
    pkg = load_world_package(world_id, worlds_dir=worlds_dir)
    return Scenario.from_dict(pkg)


def _build_future_scenario() -> Scenario:
    """Escenario independiente Año 2500: Estación Helios (cargado desde worlds/estacion_helios_2500/)."""
    return _load_scenario_from_world_pack("estacion_helios_2500")


def _build_antiquity_scenario() -> Scenario:
    """Escenario jugable Año 100 d. C.: Ostia Nova (cargado desde worlds/ostia_nova_100ce/)."""
    return _load_scenario_from_world_pack("ostia_nova_100ce")


def _build_contemporary_scenario() -> Scenario:
    """Escenario jugable Año 2026: Metrópolis Nova (cargado desde worlds/metropolis_nova_2026/)."""
    return _load_scenario_from_world_pack("metropolis_nova_2026")


def _build_aethelgard_default_scenario() -> Scenario:
    """Escenario principal Aethelgard (cargado desde worlds/aethelgard_oakhaven_1200/)."""
    return _load_scenario_from_world_pack("aethelgard_oakhaven_1200")


class EraRegistry:
    """Registro central de paquetes de época y escenarios con carga/exportación JSON."""

    _BUILTINS_ERAS = {
        "aethelgard_medieval": _build_aethelgard_medieval_era,
        "antiquity_100ce": _build_antiquity_100ce_era,
        "contemporary_2026": _build_contemporary_2026_era,
        "future_2500": _build_future_2500_era,
    }
    _BUILTINS_SCENARIOS = {
        "aethelgard_oakhaven_1200": _build_aethelgard_default_scenario,
        "ostia_nova_100ce": _build_antiquity_scenario,
        "metropolis_nova_2026": _build_contemporary_scenario,
        "estacion_helios_2500": _build_future_scenario,
    }
    _DEFAULT_SCENARIO_BY_ERA = {
        "aethelgard_medieval": "aethelgard_oakhaven_1200",
        "antiquity_100ce": "ostia_nova_100ce",
        "contemporary_2026": "metropolis_nova_2026",
        "future_2500": "estacion_helios_2500",
    }

    @classmethod
    def get_era(cls, era_id: str) -> EraPackage:
        # 1. Comprobar si existe un JSON declarativo personalizado en `eras/<era_id>.json`
        json_path = os.path.join(ERAS_DIR, f"{era_id}.json")
        if os.path.isfile(json_path):
            with open(json_path, "r", encoding="utf-8") as fh:
                return EraPackage.from_dict(json.load(fh))
        builder = cls._BUILTINS_ERAS.get(era_id)
        if not builder:
            raise ValueError(f"EraPackage desconocido: '{era_id}'. Disponibles: {cls.list_era_ids()}")
        return builder()

    @classmethod
    def get_scenario(
        cls,
        scenario_id: Optional[str] = None,
        era_id: str = "aethelgard_medieval",
        worlds_dir: str = WORLDS_DIR,
    ) -> Scenario:
        target_sid = scenario_id or cls._DEFAULT_SCENARIO_BY_ERA.get(era_id, "aethelgard_oakhaven_1200")
        # 1. Descubrimiento dinámico en `worlds/<target_sid>/` o `worlds/<target_sid>.json`
        if target_sid in discover_world_ids(worlds_dir):
            return _load_scenario_from_world_pack(target_sid, worlds_dir=worlds_dir)
        # 2. Fallback a escenarios registrados en código (si algún test inyecta uno custom)
        builder = cls._BUILTINS_SCENARIOS.get(target_sid)
        if builder:
            return builder()
        raise ValueError(
            f"Scenario desconocido: '{target_sid}'. Disponibles: {cls.list_scenario_ids(worlds_dir)}"
        )

    @classmethod
    def list_scenario_ids(cls, worlds_dir: str = WORLDS_DIR) -> List[str]:
        """Lista dinámicamente todos los escenarios/sociedades disponibles en `worlds/` + builtins."""
        ids = set(cls._BUILTINS_SCENARIOS.keys()) | set(discover_world_ids(worlds_dir))
        return sorted(ids)

    @classmethod
    def list_worlds_summary(cls, worlds_dir: str = WORLDS_DIR) -> List[Dict[str, Any]]:
        """Devuelve el catálogo dinámico con recuentos reales (biomas, pasos, salas, solares, NPCs)."""
        return list_worlds_summary(worlds_dir=worlds_dir)

    @classmethod
    def list_era_ids(cls) -> List[str]:
        ids = set(cls._BUILTINS_ERAS.keys())
        if os.path.isdir(ERAS_DIR):
            for fname in os.listdir(ERAS_DIR):
                if fname.endswith(".json"):
                    ids.add(fname[:-5])
        return sorted(ids)

    @classmethod
    def list_eras_summary(cls) -> List[Dict[str, Any]]:
        out = []
        for eid in cls.list_era_ids():
            ep = cls.get_era(eid)
            out.append({
                "era_id": ep.era_id,
                "name": ep.name,
                "version": ep.version,
                "start_year": ep.calendar.start_year,
                "currency": f"{ep.currency.name} ({ep.currency.symbol})",
                "factions_count": len(ep.factions),
                "default_scenario": cls._DEFAULT_SCENARIO_BY_ERA.get(eid),
            })
        return out

    @classmethod
    def export_builtin_manifests(cls, target_dir: str = ERAS_DIR) -> List[str]:
        """Materializa los paquetes de época incorporados como manifiestos JSON declarativos."""
        os.makedirs(target_dir, exist_ok=True)
        written = []
        for eid, builder in cls._BUILTINS_ERAS.items():
            ep = builder()
            out_path = os.path.join(target_dir, f"{eid}.json")
            with open(out_path, "w", encoding="utf-8") as fh:
                json.dump(ep.to_dict(), fh, ensure_ascii=False, indent=2)
            written.append(out_path)
        return written

    @classmethod
    def evaluate_compatibility(cls, source_era: EraPackage, target_era: EraPackage) -> Dict[str, Any]:
        """Evalúa si el paso de una época a otra es automático o requiere regla de transición."""
        if source_era.era_id == target_era.era_id:
            return {"compatible": True, "mode": "noop", "faction_map": {}, "requires_conditions": []}
        trans = source_era.compatible_transitions.get(target_era.era_id)
        if trans:
            return {
                "compatible": True,
                "mode": trans.get("mode", "transition_rule"),
                "faction_map": dict(trans.get("faction_map", {})),
                "requires_conditions": list(trans.get("requires_conditions", [])),
            }
        return {
            "compatible": False,
            "mode": "manual_configuration_required",
            "faction_map": {},
            "requires_conditions": ["explicit_transition_rule"],
        }


def era_terms(world_server: Optional[Any]) -> Dict[str, str]:
    """Devuelve léxico y moneda operativos del EraPackage activo (retrocompatible con Aethelgard/MP)."""
    ep = getattr(world_server, "era_package", None)
    if ep is None:
        return {
            "world_name": "Aethelgard",
            "settlement_name": "Oakhaven",
            "currency_symbol": "MP",
            "currency_name": "Monedas de Plata",
            "assembly_label": "Asamblea Comunal",
            "social_hub_label": "Taberna El Roble",
            "guild_label": "gremio",
        }
    return {
        "world_name": ep.get_lexicon_term("world_name", ep.name),
        "settlement_name": ep.get_lexicon_term("settlement_name", ep.name),
        "currency_symbol": ep.currency.symbol,
        "currency_name": ep.currency.name,
        "assembly_label": ep.get_lexicon_term("assembly_label", "Asamblea"),
        "social_hub_label": ep.get_lexicon_term("social_hub_label", "Centro Cívico"),
        "guild_label": ep.get_lexicon_term("guild_label", "institución"),
    }


def build_locations_and_plots_from_scenario(scenario: Scenario) -> Tuple[List[LocationSpace], List[BuildablePlot]]:
    """Convierte las definiciones declarativas de un Scenario en objetos LocationSpace y BuildablePlot."""
    locs = [
        LocationSpace(
            id=ld["id"],
            name=ld["name"],
            region=ld["region"],
            space_type=ld.get("space_type", "public"),
            owner_npc=ld.get("owner_npc"),
            description=ld.get("description", ""),
            capacity=int(ld.get("capacity", 25)),
        )
        for ld in scenario.locations
    ]
    plots = [
        BuildablePlot(
            id=pd["id"],
            name=pd["name"],
            region=pd["region"],
            area_m2=int(pd.get("area_m2", 120)),
            required_wood=int(pd.get("required_wood", 40)),
            required_stone=int(pd.get("required_stone", 50)),
            current_wood=int(pd.get("current_wood", 0)),
            current_stone=int(pd.get("current_stone", 0)),
            is_constructed=bool(pd.get("is_constructed", False)),
            building_name=pd.get("building_name"),
            builder_id=pd.get("builder_id"),
            cost_silver=pd.get("cost_silver"),
            description=pd.get("description", ""),
        )
        for pd in scenario.plots
    ]
    return locs, plots
