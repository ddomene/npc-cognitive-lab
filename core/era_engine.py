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
from dataclasses import dataclass, field, asdict
from typing import Any, Dict, List, Optional, Tuple
import copy
import json
import os
import time

from core.world_catalog import LocationSpace, BuildablePlot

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

    def to_dict(self) -> Dict[str, Any]:
        return asdict(self)

    @classmethod
    def from_dict(cls, data: Dict[str, Any]) -> "EraPackage":
        d = copy.deepcopy(data)
        d["currency"] = CurrencySpec(**d["currency"]) if isinstance(d.get("currency"), dict) else d["currency"]
        d["calendar"] = CalendarSpec(**d["calendar"]) if isinstance(d.get("calendar"), dict) else d["calendar"]
        return cls(**d)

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
    mode: str = "independent"            # "independent" | "continuous"
    start_year: Optional[int] = None
    seed: int = 42
    demography_mode: str = "lab"         # "lab" | "realistic"
    use_default_aethelgard_catalog: bool = False
    biomes: Dict[str, BiomeSpec] = field(default_factory=dict)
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
        d["biomes"] = {
            bid: (BiomeSpec(**b) if isinstance(b, dict) else b)
            for bid, b in raw_biomes.items()
        }
        return cls(**d)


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
        description="Sociedad preindustrial de 20 biomas con gremios artesanales, cámara mercantil, guardia comarcal y círculo erudito.",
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
        compatible_transitions={},
    )


def _build_future_scenario() -> Scenario:
    """Escenario independiente Año 2500: Estación Helios (3 sectores, 6 módulos, 8 NPCs)."""
    biomes = {
        "anillo_biodomo": BiomeSpec(
            id="anillo_biodomo", name="Anillo Biodomo Alfa", short_name="Biodomo", icon="🌿",
            coords_2d={"x": 420, "y": 300}, color="#10b981",
            description="Jardines hidropónicos, ágora cívica y residencias presurizadas.",
            refuge_location_id="agora_biodomo", refuge_name="Ágora del Biodomo Alfa",
            leisure_location_id="agora_biodomo", terrain_type="urbano",
            neighbors=["sector_ciencia", "muelle_orbital"],
        ),
        "sector_ciencia": BiomeSpec(
            id="sector_ciencia", name="Sector de Ciencia y Fusión", short_name="Ciencia", icon="⚛️",
            coords_2d={"x": 680, "y": 240}, color="#6366f1",
            description="Laboratorios de materiales avanzados, reactores y banco experimental.",
            refuge_location_id="modulo_laboratorio", refuge_name="Laboratorio de Fusión Helios",
            leisure_location_id="agora_biodomo", terrain_type="industrial",
            neighbors=["anillo_biodomo", "muelle_orbital"],
        ),
        "muelle_orbital": BiomeSpec(
            id="muelle_orbital", name="Muelle de Lanzaderas", short_name="Muelle", icon="🛰️",
            coords_2d={"x": 220, "y": 360}, color="#0ea5e9",
            description="Atraque de cargueros interplanetarios y almacenes de regolito.",
            refuge_location_id="hangar_logistico", refuge_name="Hangar Logístico Orbital",
            leisure_location_id="agora_biodomo", terrain_type="costa",
            neighbors=["anillo_biodomo", "sector_ciencia"],
        ),
    }
    locations = [
        {"id": "agora_biodomo", "name": "Ágora del Biodomo Alfa", "region": "anillo_biodomo", "space_type": "public", "owner_npc": "Delegada Lyra Chen", "description": "Centro cívico, archivo cuántico y punto de encuentro.", "capacity": 40},
        {"id": "habitaculos_alfa", "name": "Módulos Residenciales Alfa", "region": "anillo_biodomo", "space_type": "private", "owner_npc": "Delegada Lyra Chen", "description": "Alojamientos familiares presurizados.", "capacity": 24},
        {"id": "clinica_biodomo", "name": "Clínica Biomédica Helios", "region": "anillo_biodomo", "space_type": "commercial", "owner_npc": "Dra. Amina Okafor", "description": "Soporte médico y adaptación biológica.", "capacity": 20},
        {"id": "modulo_laboratorio", "name": "Laboratorio de Fusión Helios", "region": "sector_ciencia", "space_type": "commercial", "owner_npc": "Dr. Mateo Silva", "description": "Investigación física, nuevos materiales y reactores.", "capacity": 25},
        {"id": "taller_soporte_vital", "name": "Taller de Soporte Vital", "region": "sector_ciencia", "space_type": "commercial", "owner_npc": "Ing. Sora Takahashi", "description": "Fabricación aditiva y mantenimiento térmico.", "capacity": 20},
        {"id": "hangar_logistico", "name": "Hangar Logístico Orbital", "region": "muelle_orbital", "space_type": "commercial", "owner_npc": "Piloto Kael Vance", "description": "Tráfico de materias primas y enlaces entre colonias.", "capacity": 25},
    ]
    plots = [
        {"id": "solar_domo_beta", "name": "Anillo de Expansión Biodomo Beta", "region": "anillo_biodomo", "area_m2": 200, "required_wood": 20, "required_stone": 60},
    ]
    npcs = [
        {"name": "Dr. Mateo Silva", "age": 42, "gender": "Masculino", "role": "Físico de Materiales e Investigador", "residence_id": "habitaculos_alfa", "workplace_id": "modulo_laboratorio", "hobby": "Analizar anomalías térmicas", "shift_type": "diurnal", "pad": {"pleasure": 0.45, "arousal": 0.45, "dominance": 0.68}, "family_name": "Silva"},
        {"name": "Ing. Sora Takahashi", "age": 35, "gender": "Femenino", "role": "Ingeniera de Soporte Vital y Fusión", "residence_id": "habitaculos_alfa", "workplace_id": "taller_soporte_vital", "hobby": "Diseñar mecanismos resilientes", "shift_type": "diurnal", "pad": {"pleasure": 0.42, "arousal": 0.48, "dominance": 0.64}, "family_name": "Takahashi"},
        {"name": "Delegada Lyra Chen", "age": 48, "gender": "Femenino", "role": "Delegada de Asamblea y Mediadora", "residence_id": "habitaculos_alfa", "workplace_id": "agora_biodomo", "hobby": "Historia comparada de civilizaciones", "shift_type": "diurnal", "pad": {"pleasure": 0.40, "arousal": 0.40, "dominance": 0.78}, "family_name": "Chen"},
        {"name": "Dra. Amina Okafor", "age": 39, "gender": "Femenino", "role": "Médica y Bióloga de Biodomos", "residence_id": "habitaculos_alfa", "workplace_id": "clinica_biodomo", "hobby": "Cultivo hidropónico y medicina preventiva", "shift_type": "diurnal", "pad": {"pleasure": 0.46, "arousal": 0.38, "dominance": 0.65}, "family_name": "Okafor"},
        {"name": "Piloto Kael Vance", "age": 34, "gender": "Masculino", "role": "Piloto de Lanzadera Logística", "residence_id": "habitaculos_alfa", "workplace_id": "hangar_logistico", "hobby": "Cartografía orbital", "shift_type": "nocturnal", "pad": {"pleasure": 0.44, "arousal": 0.54, "dominance": 0.62}, "family_name": "Vance"},
        {"name": "Nora Silva", "age": 22, "gender": "Femenino", "role": "Archivista Histórica Cuántica", "residence_id": "habitaculos_alfa", "workplace_id": "agora_biodomo", "hobby": "Preservar crónicas y ensayos", "shift_type": "diurnal", "pad": {"pleasure": 0.50, "arousal": 0.44, "dominance": 0.52}, "family_name": "Silva"},
        {"name": "Comandante Erik Lind", "age": 46, "gender": "Masculino", "role": "Comandante de Seguridad de Estación", "residence_id": "habitaculos_alfa", "workplace_id": "hangar_logistico", "hobby": "Protocolos de emergencia", "shift_type": "nocturnal", "pad": {"pleasure": 0.30, "arousal": 0.50, "dominance": 0.76}, "family_name": "Lind"},
        {"name": "Tomasz Kowalski", "age": 31, "gender": "Masculino", "role": "Técnico de Suministros y Minería", "residence_id": "habitaculos_alfa", "workplace_id": "taller_soporte_vital", "hobby": "Refinado de minerales espaciales", "shift_type": "diurnal", "pad": {"pleasure": 0.38, "arousal": 0.46, "dominance": 0.58}, "family_name": "Kowalski"},
    ]
    return Scenario(
        scenario_id="estacion_helios_2500",
        era_id="future_2500",
        name="Estación Helios (Año 2500)",
        description="Escenario futurista orbital independiente con biodomos, laboratorios de fusión y redes cuánticas.",
        mode="independent",
        start_year=2500,
        seed=42,
        demography_mode="lab",
        use_default_aethelgard_catalog=False,
        biomes=biomes,
        locations=locations,
        plots=plots,
        npcs=npcs,
        initial_events=[
            {"event_type": "founding", "summary": "Inicio del ciclo orbital 2500 en la Estación Helios.", "region": "anillo_biodomo"},
        ],
    )


def _build_antiquity_scenario() -> Scenario:
    """Escenario jugable completo para Año 100 d. C. (Ostia Nova — 4 biomas, 12 salas, 16 NPCs)."""
    biomes = {
        "foro_ciudad": BiomeSpec(
            id="foro_ciudad", name="Foro de Ostia Nova", short_name="Foro", icon="🏛️",
            coords_2d={"x": 450, "y": 300}, color="#d97706",
            description="Corazón cívico porticado con la Curia, las termas y la biblioteca de papiros.",
            refuge_location_id="termas_publicas", refuge_name="Termas Públicas del Foro",
            leisure_location_id="termas_publicas", terrain_type="urbano",
            neighbors=["puerto_antiguo", "campos_olivo", "cantera_marmol"],
        ),
        "puerto_antiguo": BiomeSpec(
            id="puerto_antiguo", name="Puerto de Ánforas", short_name="Puerto", icon="⛵",
            coords_2d={"x": 220, "y": 360}, color="#0284c7",
            description="Muelles de piedra, almacenes de grano y astilleros mercantes del Mare Internum.",
            refuge_location_id="almacen_anforas", refuge_name="Almacén Portuario de Ánforas",
            leisure_location_id="taberna_marineros", terrain_type="costa",
            neighbors=["foro_ciudad"],
        ),
        "campos_olivo": BiomeSpec(
            id="campos_olivo", name="Colinas de Olivos", short_name="Olivares", icon="🫒",
            coords_2d={"x": 680, "y": 240}, color="#65a30d",
            description="Villas agrícolas, lagares de aceite y hornos cerámicos rurales.",
            refuge_location_id="villa_olivar", refuge_name="Villa Agrícola de los Olivos",
            leisure_location_id="termas_publicas", terrain_type="granja",
            neighbors=["foro_ciudad", "cantera_marmol"],
        ),
        "cantera_marmol": BiomeSpec(
            id="cantera_marmol", name="Cantera de Mármol y Arcilla", short_name="Cantera", icon="⛏️",
            coords_2d={"x": 680, "y": 420}, color="#64748b",
            description="Vetas de mármol blanco, arcillas refractarias y hornos de cal.",
            refuge_location_id="barracones_cantera_antigua", refuge_name="Barracones de Canteros",
            leisure_location_id="termas_publicas", terrain_type="cantera",
            neighbors=["foro_ciudad", "campos_olivo"],
        ),
    }
    locations = [
        {"id": "curia_foro", "name": "Curia del Senado", "region": "foro_ciudad", "space_type": "public", "owner_npc": "Lucio Valerio", "description": "Sala columnada de deliberación y decretos.", "capacity": 30},
        {"id": "termas_publicas", "name": "Termas Públicas del Foro", "region": "foro_ciudad", "space_type": "commercial", "owner_npc": "Livia", "description": "Centro de baño, tertulia cívica y descanso.", "capacity": 30},
        {"id": "biblioteca_papiros", "name": "Biblioteca de Papiros del Pórtico", "region": "foro_ciudad", "space_type": "public", "owner_npc": "Hipatia de Ostia", "description": "Archivo de rollos sobre medicina, astronomía y técnica.", "capacity": 20},
        {"id": "taller_anforas", "name": "Taller de Ánforas y Hornos", "region": "foro_ciudad", "space_type": "commercial", "owner_npc": "Flavia", "description": "Obrador de cerámica refractaria y alfarería fina.", "capacity": 16},
        {"id": "casa_valerio", "name": "Domus de los Valerios", "region": "foro_ciudad", "space_type": "private", "owner_npc": "Lucio Valerio", "description": "Residencia urbana con atrio interior.", "capacity": 12},
        {"id": "casa_alfareros", "name": "Ínsula de los Alfareros", "region": "foro_ciudad", "space_type": "private", "owner_npc": "Flavia", "description": "Viviendas familiares del Collegium.", "capacity": 16},
        {"id": "muelle_antiguo", "name": "Muelles del Mare Internum", "region": "puerto_antiguo", "space_type": "public", "owner_npc": None, "description": "Atraque de naves mercantes y descarga de grano.", "capacity": 30},
        {"id": "almacen_anforas", "name": "Almacén Portuario de Ánforas", "region": "puerto_antiguo", "space_type": "commercial", "owner_npc": "Cayo Navio", "description": "Bodega cubierta de aceite, vino y mineral.", "capacity": 20},
        {"id": "taberna_marineros", "name": "Caupona del Faro", "region": "puerto_antiguo", "space_type": "commercial", "owner_npc": "Tulia", "description": "Posada marinera donde circulan noticias de ultramar.", "capacity": 24},
        {"id": "villa_olivar", "name": "Villa Agrícola de los Olivos", "region": "campos_olivo", "space_type": "commercial", "owner_npc": "Quinto", "description": "Prensa de aceite, granero y albergue campesino.", "capacity": 20},
        {"id": "cantera_marmol_frente", "name": "Frente de Cantera de Mármol", "region": "cantera_marmol", "space_type": "public", "owner_npc": None, "description": "Corte abierto de piedra caliza, sílice y arcilla.", "capacity": 20},
        {"id": "barracones_cantera_antigua", "name": "Barracones de Canteros", "region": "cantera_marmol", "space_type": "private", "owner_npc": "Sexto", "description": "Refugio cubierto y taller de cuñas de bronce.", "capacity": 16},
    ]
    plots = [
        {"id": "solar_acueducto", "name": "Solar del Acueducto Norte", "region": "foro_ciudad", "cost_silver": 80.0, "description": "Parcela para ampliar el suministro de agua al foro."},
        {"id": "solar_horno_comunal", "name": "Solar del Gran Horno Cerámico", "region": "cantera_marmol", "cost_silver": 65.0, "description": "Espacio para un horno de alta temperatura junto a las vetas de sílice."},
        {"id": "solar_faro_puerto", "name": "Solar de la Torre del Faro", "region": "puerto_antiguo", "cost_silver": 95.0, "description": "Torre costera para guiar trirremes nocturnos."},
    ]
    npcs = [
        {"name": "Flavia", "age": 34, "gender": "Femenino", "role": "Maestra Alfarera de Ánforas", "residence_id": "casa_alfareros", "workplace_id": "taller_anforas", "hobby": "Estudiar arcillas y minerales al calor", "shift_type": "diurnal", "pad": {"pleasure": 0.40, "arousal": 0.45, "dominance": 0.62}, "family_name": "Fabia"},
        {"name": "Marco Fabia", "age": 19, "gender": "Masculino", "role": "Aprendiz Alfarero", "residence_id": "casa_alfareros", "workplace_id": "taller_anforas", "hobby": "Experimentar con mezclas de horno", "shift_type": "diurnal", "pad": {"pleasure": 0.45, "arousal": 0.50, "dominance": 0.38}, "family_name": "Fabia"},
        {"name": "Hipatia de Ostia", "age": 42, "gender": "Femenino", "role": "Filósofa Natural y Bibliotecaria", "residence_id": "casa_valerio", "workplace_id": "biblioteca_papiros", "hobby": "Lectura de tratados y astronomía", "shift_type": "diurnal", "pad": {"pleasure": 0.35, "arousal": 0.40, "dominance": 0.72}, "family_name": "Aurelia"},
        {"name": "Lucio Valerio", "age": 54, "gender": "Masculino", "role": "Senador y Magistrado Local", "residence_id": "casa_valerio", "workplace_id": "curia_foro", "hobby": "Debate político y lectura histórica", "shift_type": "diurnal", "pad": {"pleasure": 0.30, "arousal": 0.35, "dominance": 0.85}, "family_name": "Valerio"},
        {"name": "Livia", "age": 39, "gender": "Femenino", "role": "Administradora de Termas", "residence_id": "casa_valerio", "workplace_id": "termas_publicas", "hobby": "Tertulia y música de lira", "shift_type": "diurnal", "pad": {"pleasure": 0.55, "arousal": 0.45, "dominance": 0.60}, "family_name": "Valerio"},
        {"name": "Cayo Navio", "age": 47, "gender": "Masculino", "role": "Naviero y Mercader Marítimo", "residence_id": "almacen_anforas", "workplace_id": "almacen_anforas", "hobby": "Navegar y tasar cargamentos", "shift_type": "diurnal", "pad": {"pleasure": 0.35, "arousal": 0.55, "dominance": 0.75}, "family_name": "Navio"},
        {"name": "Tulia", "age": 31, "gender": "Femenino", "role": "Tabernera del Faro", "residence_id": "taberna_marineros", "workplace_id": "taberna_marineros", "hobby": "Canto y relatos de navegantes", "shift_type": "nocturnal", "pad": {"pleasure": 0.50, "arousal": 0.50, "dominance": 0.58}, "family_name": "Navio"},
        {"name": "Galeno Menor", "age": 45, "gender": "Masculino", "role": "Médico Galénico", "residence_id": "casa_alfareros", "workplace_id": "biblioteca_papiros", "hobby": "Botánica y estudio de hierbas", "shift_type": "diurnal", "pad": {"pleasure": 0.30, "arousal": 0.35, "dominance": 0.65}, "family_name": "Aurelia"},
        {"name": "Quinto", "age": 50, "gender": "Masculino", "role": "Campesino Olivarero", "residence_id": "villa_olivar", "workplace_id": "villa_olivar", "hobby": "Cuidar huertos y prensas", "shift_type": "diurnal", "pad": {"pleasure": 0.42, "arousal": 0.35, "dominance": 0.50}, "family_name": "Agricola"},
        {"name": "Sexto", "age": 37, "gender": "Masculino", "role": "Cantero y Fundidor de Bronce", "residence_id": "barracones_cantera_antigua", "workplace_id": "barracones_cantera_antigua", "hobby": "Forjar cuñas de bronce y tallar piedra", "shift_type": "diurnal", "pad": {"pleasure": 0.30, "arousal": 0.48, "dominance": 0.60}, "family_name": "Petra"},
        {"name": "Decio", "age": 29, "gender": "Masculino", "role": "Centurión de Cohorte Urbana", "residence_id": "casa_valerio", "workplace_id": "curia_foro", "hobby": "Patrullar caminos y entrenamiento", "shift_type": "nocturnal", "pad": {"pleasure": 0.25, "arousal": 0.55, "dominance": 0.78}, "family_name": "Valerio"},
        {"name": "Sabina", "age": 27, "gender": "Femenino", "role": "Escriba y Retórica", "residence_id": "casa_alfareros", "workplace_id": "biblioteca_papiros", "hobby": "Escribir crónicas en papiro", "shift_type": "diurnal", "pad": {"pleasure": 0.48, "arousal": 0.42, "dominance": 0.55}, "family_name": "Fabia"},
    ]
    return Scenario(
        scenario_id="ostia_nova_100ce",
        era_id="antiquity_100ce",
        name="Ostia Nova (Año 100 d. C.)",
        description="Polis portuaria mediterránea ideal para probar ciencia emergente desde cerámica/bronce y evolución continua a través de siglos.",
        mode="continuous",
        start_year=100,
        seed=42,
        demography_mode="realistic",
        use_default_aethelgard_catalog=False,
        biomes=biomes,
        locations=locations,
        plots=plots,
        npcs=npcs,
        initial_events=[
            {"event_type": "founding", "summary": "Se inaugura el registro cívico del Foro de Ostia Nova en el año 100 d. C.", "region": "foro_ciudad"},
        ],
    )


def _build_contemporary_scenario() -> Scenario:
    """Escenario jugable completo para Año 2026 (Metrópolis Nova — 4 distritos, 10 salas, 12 NPCs)."""
    biomes = {
        "distrito_central": BiomeSpec(
            id="distrito_central", name="Distrito Central", short_name="Centro", icon="🏙️",
            coords_2d={"x": 450, "y": 300}, color="#2563eb",
            description="Núcleo cívico con el ayuntamiento, la hemeroteca digital y plazas peatonales.",
            refuge_location_id="biblioteca_civica", refuge_name="Biblioteca y Hemeroteca Cívica",
            leisure_location_id="cafe_central", terrain_type="urbano",
            neighbors=["campus_cientifico", "parque_industrial", "puerto_logistico"],
        ),
        "campus_cientifico": BiomeSpec(
            id="campus_cientifico", name="Campus Universitario", short_name="Campus", icon="🔬",
            coords_2d={"x": 660, "y": 220}, color="#7c3aed",
            description="Laboratorios abiertos de materiales, energía limpia y computación.",
            refuge_location_id="laboratorio_campus", refuge_name="Laboratorio Abierto del Campus",
            leisure_location_id="cafe_central", terrain_type="urbano",
            neighbors=["distrito_central", "parque_industrial"],
        ),
        "parque_industrial": BiomeSpec(
            id="parque_industrial", name="Parque Industrial Limpio", short_name="Industria", icon="🏭",
            coords_2d={"x": 660, "y": 420}, color="#475569",
            description="Plantas de prototipado, talleres CNC y subestaciones eléctricas.",
            refuge_location_id="planta_prototipos", refuge_name="Planta de Prototipado Industrial",
            leisure_location_id="cafe_central", terrain_type="industrial",
            neighbors=["distrito_central", "campus_cientifico"],
        ),
        "puerto_logistico": BiomeSpec(
            id="puerto_logistico", name="Terminal Portuaria Automatizada", short_name="Puerto", icon="🚢",
            coords_2d={"x": 220, "y": 360}, color="#0891b2",
            description="Centro intermodal de contenedores, aduanas y comercio internacional.",
            refuge_location_id="centro_logistico", refuge_name="Centro de Control Logístico",
            leisure_location_id="cafe_central", terrain_type="costa",
            neighbors=["distrito_central"],
        ),
    }
    locations = [
        {"id": "ayuntamiento_central", "name": "Ayuntamiento de Metrópolis Nova", "region": "distrito_central", "space_type": "public", "owner_npc": "Marta Soler", "description": "Sede del pleno municipal y presupuestos abiertos.", "capacity": 40},
        {"id": "biblioteca_civica", "name": "Biblioteca y Hemeroteca Cívica", "region": "distrito_central", "space_type": "public", "owner_npc": "Clara Vega", "description": "Repositorio ciudadano y sala de investigación.", "capacity": 30},
        {"id": "cafe_central", "name": "Café Coworking Central", "region": "distrito_central", "space_type": "commercial", "owner_npc": "Hugo Méndez", "description": "Espacio de encuentro entre técnicos, periodistas y emprendedores.", "capacity": 30},
        {"id": "residencia_centro", "name": "Edificio Residencial Sol", "region": "distrito_central", "space_type": "private", "owner_npc": "Marta Soler", "description": "Bloque de apartamentos céntricos.", "capacity": 24},
        {"id": "laboratorio_campus", "name": "Laboratorio Abierto del Campus", "region": "campus_cientifico", "space_type": "commercial", "owner_npc": "Dra. Elena Rivas", "description": "Laboratorio de ciencia de materiales y pruebas controladas.", "capacity": 20},
        {"id": "residencia_campus", "name": "Residencia Universitaria Norte", "region": "campus_cientifico", "space_type": "private", "owner_npc": "Dra. Elena Rivas", "description": "Alojamiento de investigadores y doctorandos.", "capacity": 24},
        {"id": "planta_prototipos", "name": "Planta de Prototipado Industrial", "region": "parque_industrial", "space_type": "commercial", "owner_npc": "Javier Ortiz", "description": "Talleres CNC, hornos de inducción y banco de pruebas.", "capacity": 25},
        {"id": "residencia_obrera", "name": "Cooperativa de Viviendas Este", "region": "parque_industrial", "space_type": "private", "owner_npc": "Javier Ortiz", "description": "Bloque residencial de técnicos industriales.", "capacity": 24},
        {"id": "centro_logistico", "name": "Centro de Control Logístico", "region": "puerto_logistico", "space_type": "commercial", "owner_npc": "Sofía Pardo", "description": "Gestión de cadenas de suministro y contenedores.", "capacity": 20},
        {"id": "clinica_urbana", "name": "Clínica de Salud Comunitaria", "region": "distrito_central", "space_type": "commercial", "owner_npc": "Dra. Nadia Benítez", "description": "Centro médico de atención primaria y prevención.", "capacity": 20},
    ]
    plots = [
        {"id": "solar_microrred", "name": "Solar de Microrred Solar Comunitaria", "region": "parque_industrial", "cost_silver": 120.0, "description": "Instalación de almacenamiento y generación limpia."},
        {"id": "solar_incubadora", "name": "Solar de Incubadora Pública", "region": "campus_cientifico", "cost_silver": 100.0, "description": "Espacio para transferir prototipos universitarios a industria."},
    ]
    npcs = [
        {"name": "Dra. Elena Rivas", "age": 38, "gender": "Femenino", "role": "Ingeniera de Materiales e Investigadora", "residence_id": "residencia_campus", "workplace_id": "laboratorio_campus", "hobby": "Estudiar física de materiales y lectura científica", "shift_type": "diurnal", "pad": {"pleasure": 0.45, "arousal": 0.48, "dominance": 0.70}, "family_name": "Rivas"},
        {"name": "Javier Ortiz", "age": 41, "gender": "Masculino", "role": "Técnico Industrial y Sindicalista", "residence_id": "residencia_obrera", "workplace_id": "planta_prototipos", "hobby": "Fabricar prototipos mecánicos en taller", "shift_type": "diurnal", "pad": {"pleasure": 0.38, "arousal": 0.45, "dominance": 0.65}, "family_name": "Ortiz"},
        {"name": "Marta Soler", "age": 46, "gender": "Femenino", "role": "Concejala de Urbanismo", "residence_id": "residencia_centro", "workplace_id": "ayuntamiento_central", "hobby": "Debate cívico y planificación comunitaria", "shift_type": "diurnal", "pad": {"pleasure": 0.35, "arousal": 0.42, "dominance": 0.80}, "family_name": "Soler"},
        {"name": "Sofía Pardo", "age": 36, "gender": "Femenino", "role": "Gerente de Logística y Emprendedora", "residence_id": "residencia_centro", "workplace_id": "centro_logistico", "hobby": "Analizar mercados y rutas marítimas", "shift_type": "diurnal", "pad": {"pleasure": 0.42, "arousal": 0.55, "dominance": 0.76}, "family_name": "Pardo"},
        {"name": "Clara Vega", "age": 33, "gender": "Femenino", "role": "Periodista de Investigación y Archivista", "residence_id": "residencia_campus", "workplace_id": "biblioteca_civica", "hobby": "Escribir crónicas y contrastar fuentes", "shift_type": "diurnal", "pad": {"pleasure": 0.44, "arousal": 0.50, "dominance": 0.62}, "family_name": "Vega"},
        {"name": "Dra. Nadia Benítez", "age": 39, "gender": "Femenino", "role": "Médica de Atención Primaria", "residence_id": "residencia_centro", "workplace_id": "clinica_urbana", "hobby": "Botánica urbana y medicina preventiva", "shift_type": "diurnal", "pad": {"pleasure": 0.40, "arousal": 0.40, "dominance": 0.66}, "family_name": "Benítez"},
        {"name": "Hugo Méndez", "age": 29, "gender": "Masculino", "role": "Operario de Servicios y Hostelería", "residence_id": "residencia_obrera", "workplace_id": "cafe_central", "hobby": "Música en directo y tertulia", "shift_type": "nocturnal", "pad": {"pleasure": 0.55, "arousal": 0.50, "dominance": 0.52}, "family_name": "Méndez"},
        {"name": "Lucas Rivas", "age": 21, "gender": "Masculino", "role": "Investigador Junior de Datos", "residence_id": "residencia_campus", "workplace_id": "laboratorio_campus", "hobby": "Programación y astronomía", "shift_type": "diurnal", "pad": {"pleasure": 0.50, "arousal": 0.52, "dominance": 0.45}, "family_name": "Rivas"},
        {"name": "Inspector Raúl Mora", "age": 44, "gender": "Masculino", "role": "Inspector de Protección Civil", "residence_id": "residencia_centro", "workplace_id": "ayuntamiento_central", "hobby": "Senderismo y vigilancia urbana", "shift_type": "nocturnal", "pad": {"pleasure": 0.28, "arousal": 0.52, "dominance": 0.74}, "family_name": "Mora"},
        {"name": "Irene Ortiz", "age": 24, "gender": "Femenino", "role": "Técnica de Redes Eléctricas", "residence_id": "residencia_obrera", "workplace_id": "planta_prototipos", "hobby": "Energía solar y carpintería", "shift_type": "diurnal", "pad": {"pleasure": 0.46, "arousal": 0.46, "dominance": 0.58}, "family_name": "Ortiz"},
    ]
    return Scenario(
        scenario_id="metropolis_nova_2026",
        era_id="contemporary_2026",
        name="Metrópolis Nova (Año 2026)",
        description="Escenario contemporáneo independiente que demuestra el funcionamiento del mismo motor universal sin dependencias medievales.",
        mode="independent",
        start_year=2026,
        seed=42,
        demography_mode="lab",
        use_default_aethelgard_catalog=False,
        biomes=biomes,
        locations=locations,
        plots=plots,
        npcs=npcs,
        initial_events=[
            {"event_type": "founding", "summary": "Inicio del ejercicio cívico 2026 en Metrópolis Nova.", "region": "distrito_central"},
        ],
    )


def _build_aethelgard_default_scenario() -> Scenario:
    return Scenario(
        scenario_id="aethelgard_oakhaven_1200",
        era_id="aethelgard_medieval",
        name="Aethelgard — Valle de Oakhaven (1200 d. C.)",
        description="Escenario principal completo con 20 biomas, 162 ubicaciones, 100 solares y 205 NPCs orgánicos.",
        mode="continuous",
        start_year=1200,
        seed=42,
        demography_mode="lab",
        use_default_aethelgard_catalog=True,
    )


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
    def get_scenario(cls, scenario_id: Optional[str] = None, era_id: str = "aethelgard_medieval") -> Scenario:
        target_sid = scenario_id or cls._DEFAULT_SCENARIO_BY_ERA.get(era_id, "aethelgard_oakhaven_1200")
        builder = cls._BUILTINS_SCENARIOS.get(target_sid)
        if not builder:
            raise ValueError(f"Scenario desconocido: '{target_sid}'. Disponibles: {list(cls._BUILTINS_SCENARIOS.keys())}")
        return builder()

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
        )
        for pd in scenario.plots
    ]
    return locs, plots
