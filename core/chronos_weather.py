# -*- coding: utf-8 -*-
"""
Módulo de Tiempo Atmosférico, Ciclo Circadiano y Microclimas por Bioma (`core/chronos_weather.py`).

Simula:
1. Ciclo Día / Noche continuo de 24 horas (horas, minutos, fases solares y lunares).
2. Año Real de 365 Días Astronómicos (Primavera 91d, Verano 92d, Otoño 91d, Invierno 91d).
3. Microclimas Espaciales Independientes para TODOS los biomas (`1..N`) del mundo/sociedad activo:
   - Cada bioma calcula su clima, temperatura y viento desde sus metadatos declarativos
     (`climate_weights`, `temperature_offset`, `initial_weather`, `terrain_type`).
   - Propagación Dinámica de Frentes Meteorológicos entre biomas vecinos en `self.topology`.
   - Evaluación en tiempo real de los pasos (`0..E`) definidos en `self.topology`.
4. Modificadores climáticos sobre la homeostasis, el estado afectivo (PAD) y las rutinas de los NPCs.
"""
from dataclasses import dataclass
from typing import Dict, List, Any, Optional
import math
import random

from core.spatial_topology import SpatialTopologyNetwork


@dataclass
class WeatherState:
    id: str
    name: str
    icon: str
    temperature_offset: float
    light_level: float        # 0.0 (oscuridad total) a 1.0 (máxima luz)
    precipitation: float      # 0.0 a 1.0
    wind_speed_kmh: float
    description: str
    mood_impact_pleasure: float
    mood_impact_arousal: float


class ChronosWeatherEngine:
    """
    Motor cronológico, circadiano y meteorológico espacial universal.
    1 Tick = 15 minutos simulados; 96 Ticks = 1 Día; 365 Días = 1 Año Astronómico.
    """
    REAL_SECONDS_PER_TICK_NORMAL: float = 150.0  # 96 ticks * 150s = 14,400s = 4h
    SIMULATED_MINUTES_PER_TICK: int = 15
    TICKS_PER_DAY: int = 96
    DAYS_PER_YEAR: int = 365

    SEASONS = [
        {"id": "primavera", "name": "Primavera", "icon": "🌸", "days": 91, "base_temp": 17.5, "daylight_hours": (6, 20), "description": "Brotan las flores; deshielos en las cumbres y temporada de siembra."},
        {"id": "verano", "name": "Verano", "icon": "☀️", "days": 92, "base_temp": 28.0, "daylight_hours": (5, 21), "description": "Jornadas largas y calurosas; cosechas de estío y riesgo de bochorno."},
        {"id": "otono", "name": "Otoño", "icon": "🍂", "days": 91, "base_temp": 14.0, "daylight_hours": (7, 19), "description": "Viento racheado y brumas frecuentes; recolección y acopio de provisiones."},
        {"id": "invierno", "name": "Invierno", "icon": "❄️", "days": 91, "base_temp": 3.5, "daylight_hours": (8, 18), "description": "Nieve en cotas altas, heladas nocturnas y máxima demanda de abrigo."}
    ]

    WEATHER_PRESETS: Dict[str, WeatherState] = {
        "despejado": WeatherState("despejado", "Soleado y Despejado", "☀️", 2.0, 1.0, 0.0, 10.0, "Cielo limpio y azul con suave brisa.", 0.15, -0.05),
        "parcial_nublado": WeatherState("parcial_nublado", "Parcialmente Nublado", "⛅", 0.0, 0.85, 0.0, 15.0, "Nubes blancas dispersas que tamizan la luz solar.", 0.05, 0.0),
        "nublado": WeatherState("nublado", "Nublado y Gris", "☁️", -2.0, 0.60, 0.0, 20.0, "Cielo cubierto de nubes cenicientas.", -0.05, 0.05),
        "lluvia_suave": WeatherState("lluvia_suave", "Lluvia Fina y Templada", "🌧️", -3.5, 0.45, 0.40, 18.0, "Llovizna persistente que humedece los caminos y refresca los tejados.", -0.05, 0.10),
        "tormenta": WeatherState("tormenta", "Tormenta con Truenos", "⛈️", -5.0, 0.30, 0.85, 45.0, "Chubasco intenso acompañado de relámpagos y truenos lejanos.", -0.20, 0.40),
        "niebla": WeatherState("niebla", "Niebla Densa", "🌫️", -1.5, 0.40, 0.20, 5.0, "Bruma espesa que reduce la visibilidad a pocos pasos.", -0.10, 0.15),
        "nieve": WeatherState("nieve", "Nevisca Copiosa", "❄️", -8.0, 0.50, 0.60, 25.0, "Copos densos de nieve cubren los aleros y las piedras de blanco.", -0.15, 0.20),
        "viento_fuerte": WeatherState("viento_fuerte", "Viento Huracanado", "💨", -3.0, 0.70, 0.0, 55.0, "Ráfagas violentas de viento que hacen crujir las ramas y batir puertas.", -0.10, 0.30),
        "ola_calor": WeatherState("ola_calor", "Bochorno Asfixiante", "🔥", +6.0, 0.95, 0.0, 8.0, "Calor abrasador que hace hervir el aire en el suelo.", -0.20, 0.25)
    }

    # Arquetipos climáticos de respaldo por tipo de terreno o ID clásico
    DEFAULT_CLIMATE_WEIGHTS: Dict[str, int] = {
        "despejado": 35, "parcial_nublado": 30, "nublado": 15, "lluvia_suave": 15, "tormenta": 5
    }
    BIOME_CLIMATE_ARCHETYPES: Dict[str, Dict[str, int]] = {
        bid: dict(bnode.climate_weights)
        for bid, bnode in SpatialTopologyNetwork.BIOMES.items()
    }

    def __init__(
        self,
        start_tick: int = 0,
        start_year: int = 1200,
        year_suffix: str = "d. C.",
        custom_biomes: Optional[Dict[str, Any]] = None,
        topology: Optional[SpatialTopologyNetwork] = None,
        hub_biome_id: Optional[str] = None,
        ticks_per_day: int = 96,
        days_per_year: int = 365,
        seed: Optional[int] = None,
    ):
        self.tick = start_tick
        self.start_year = int(start_year)
        self.year_suffix = year_suffix
        self.ticks_per_day = max(4, int(ticks_per_day))
        self.days_per_year = max(4, int(days_per_year))
        self.custom_biomes: Optional[Dict[str, Any]] = custom_biomes
        self.seed: Optional[int] = int(seed) if seed is not None else None
        self._rng = random.Random(self.seed) if self.seed is not None else random.Random()

        if topology is not None:
            self.topology = topology
        elif custom_biomes:
            self.topology = SpatialTopologyNetwork.from_biomes_dict(custom_biomes, hub_biome_id=hub_biome_id)
        else:
            self.topology = SpatialTopologyNetwork(hub_biome_id=hub_biome_id)

        self.hub_biome_id: str = (
            hub_biome_id
            if (hub_biome_id and hub_biome_id in self.topology.biomes)
            else self.topology.hub_biome_id
        )
        self.biome_weathers: Dict[str, str] = {}
        self.biome_durations: Dict[str, int] = {}
        self._initialize_spatial_microclimates()

    def seed_rng(self, seed: Optional[int]):
        """Re-siembra deterministamente el generador meteorológico con `world_seed` (PFC §5)."""
        self.seed = int(seed) if seed is not None else None
        self._rng = random.Random(self.seed) if self.seed is not None else random.Random()

    def _initialize_spatial_microclimates(self):
        """Inicializa microclimas coherentes e independientes para los `1..N` biomas del grafo activo."""
        for b_id, b_node in self.topology.biomes.items():
            init_w = getattr(b_node, "initial_weather", "despejado") or "despejado"
            if init_w not in self.WEATHER_PRESETS:
                init_w = "despejado"
            self.biome_weathers[b_id] = init_w
            self.biome_durations[b_id] = self._rng.randint(12, 32)

    def sync_biome(self, biome_id: str):
        """Registra un bioma añadido dinámicamente en tiempo de ejecución dentro del motor climático."""
        if biome_id in self.biome_weathers:
            return
        b_node = self.topology.biomes.get(biome_id)
        init_w = getattr(b_node, "initial_weather", "despejado") if b_node else "despejado"
        if init_w not in self.WEATHER_PRESETS:
            init_w = "despejado"
        self.biome_weathers[biome_id] = init_w
        self.biome_durations[biome_id] = self._rng.randint(12, 32)

    def _resolve_biome_id(self, biome_id: Optional[str] = None) -> str:
        if biome_id and biome_id in self.biome_weathers:
            return biome_id
        if self.hub_biome_id and self.hub_biome_id in self.biome_weathers:
            return self.hub_biome_id
        if self.biome_weathers:
            return next(iter(self.biome_weathers.keys()))
        return biome_id or "valle"

    @property
    def current_weather_id(self) -> str:
        """Devuelve el clima del bioma principal (`hub_biome_id`) del escenario activo."""
        hub = self._resolve_biome_id(self.hub_biome_id)
        return self.biome_weathers.get(hub, "despejado")

    @property
    def calendar_year(self) -> int:
        """Año histórico de calendario de la época configurada (p. ej. 100 d. C., 1200, 2026, 2500)."""
        return self.start_year + (self.year - 1)

    @property
    def formatted_calendar_year(self) -> str:
        return f"{self.calendar_year} {self.year_suffix}".strip()

    def configure_calendar(self, ticks_per_day: int = 96, days_per_year: int = 365):
        """Configura la duración del día y del año según `EraPackage.calendar` (PFC §4)."""
        self.ticks_per_day = max(4, int(ticks_per_day))
        self.days_per_year = max(4, int(days_per_year))

    def sync_weather_after_jump(self, elapsed_ticks: int = 1) -> Dict[str, Any]:
        """Actualiza los microclimas espaciales tras un salto temporal comprimido sin re-sumar `self.tick`."""
        step_ticks = max(1, int(elapsed_ticks))
        for b_id in list(self.topology.biomes.keys()):
            self.biome_durations[b_id] = self.biome_durations.get(b_id, 16) - step_ticks
            if self.biome_durations[b_id] <= 0:
                self._mutate_biome_weather(b_id)
                self.biome_durations[b_id] = self._rng.randint(16, 40)
        return self.get_atmospheric_state(self.hub_biome_id)

    @property
    def total_days(self) -> int:
        return (self.tick // self.ticks_per_day) + 1

    @property
    def year(self) -> int:
        """Año simulado según `self.days_per_year` configurado por el EraPackage."""
        return ((self.total_days - 1) // self.days_per_year) + 1

    @property
    def day_of_year(self) -> int:
        """Día actual dentro del año astronómico (1 a `self.days_per_year`)."""
        return ((self.total_days - 1) % self.days_per_year) + 1

    @property
    def season_info(self) -> Dict[str, Any]:
        """Calcula la estación y el día dentro de la estación escalando proporcionalmente a `self.days_per_year`."""
        d = self.day_of_year
        if self.days_per_year == 365:
            season_lengths = [s["days"] for s in self.SEASONS]
        else:
            q = max(1, self.days_per_year // 4)
            rem = max(0, self.days_per_year - q * 4)
            season_lengths = [q + (1 if i < rem else 0) for i in range(4)]
        accum = 0
        for idx, (s, s_len) in enumerate(zip(self.SEASONS, season_lengths)):
            if d <= accum + s_len:
                return {"index": idx, "season": s, "day": d - accum, "total_days": s_len}
            accum += s_len
        return {"index": 3, "season": self.SEASONS[3], "day": season_lengths[3], "total_days": season_lengths[3]}

    @property
    def season_index(self) -> int:
        return self.season_info["index"]

    @property
    def season(self) -> Dict[str, Any]:
        return self.season_info["season"]

    @property
    def season_day(self) -> int:
        return self.season_info["day"]

    @property
    def season_total_days(self) -> int:
        return self.season_info["total_days"]

    @property
    def hour(self) -> int:
        day_tick = self.tick % self.ticks_per_day
        return int((day_tick * 24) // self.ticks_per_day) % 24

    @property
    def minute(self) -> int:
        day_tick = self.tick % self.ticks_per_day
        total_min = int((day_tick * 1440) // self.ticks_per_day)
        return total_min % 60

    @property
    def formatted_time(self) -> str:
        return f"{self.hour:02d}:{self.minute:02d}"

    @property
    def time_phase(self) -> Dict[str, str]:
        h = self.hour
        if 5 <= h < 7:
            return {"id": "alba", "name": "Alba / Despertar", "icon": "🌅", "desc": "Primeras luces del alba; comienza la jornada en la comunidad."}
        elif 7 <= h < 13:
            return {"id": "manana", "name": "Mañana Plena", "icon": "☀️", "desc": "Máxima actividad en mercados, talleres, laboratorios y centros cívicos."}
        elif 13 <= h < 15:
            return {"id": "mediodia", "name": "Mediodía & Comida", "icon": "🍲", "desc": "Pausa en las faenas para el almuerzo y descanso comunitario."}
        elif 15 <= h < 19:
            return {"id": "tarde", "name": "Tarde Productiva", "icon": "🌤️", "desc": "Segunda jornada de trabajo, intercambios comerciales y estudio."}
        elif 19 <= h < 22:
            return {"id": "ocaso", "name": "Ocaso & Velada", "icon": "🌆", "desc": "Cierre de talleres; calles concurridas y espacios sociales animados."}
        else:
            return {"id": "noche", "name": "Noche & Reposo", "icon": "🌙", "desc": "Horas nocturnas; la mayoría de vecinos descansa en sus hogares."}

    @property
    def is_night(self) -> bool:
        return self.hour >= 22 or self.hour < 6

    def calculate_temperature(self, biome_id: Optional[str] = None) -> float:
        """Calcula la temperatura actual considerando estación, hora, metadatos del bioma y clima local."""
        target_id = self._resolve_biome_id(biome_id)
        b_node = self.topology.biomes.get(target_id)
        terrain = (getattr(b_node, "terrain_type", "") or "").lower()

        # En entornos subterráneos la temperatura es estable (14-15°C)
        if target_id == "subterraneo" or "subterraneo" in terrain or "caverna" in terrain:
            return 14.5 + (0.5 if self.season_index == 1 else -0.5)

        base = self.season["base_temp"]
        h_rad = (self.hour - 14) * (2 * math.pi / 24)
        diurnal_variation = math.cos(h_rad) * 5.5

        b_off = float(getattr(b_node, "temperature_offset", 0.0)) if b_node is not None else 0.0

        # En desiertos áridos, fuerte caída térmica nocturna
        if (target_id == "desierto" or "arido" in terrain or "dunas" in terrain) and self.is_night:
            b_off = -4.0

        w_id = self.biome_weathers.get(target_id, "despejado")
        w_off = self.WEATHER_PRESETS.get(w_id, self.WEATHER_PRESETS["despejado"]).temperature_offset
        return round(base + diurnal_variation + b_off + w_off, 1)

    def advance_time(self, ticks: int = 1) -> Dict[str, Any]:
        """
        Avanza el tiempo y actualiza los microclimas independientes de todos los biomas activos,
        calculando la propagación espacial de frentes meteorológicos por `self.topology`.
        """
        step_ticks = max(1, ticks)
        self.tick += step_ticks

        for b_id in list(self.topology.biomes.keys()):
            self.biome_durations[b_id] = self.biome_durations.get(b_id, 16) - step_ticks
            if self.biome_durations[b_id] <= 0:
                self._mutate_biome_weather(b_id)
                self.biome_durations[b_id] = self._rng.randint(16, 40)  # 4 a 10 horas

        return self.get_atmospheric_state(self.hub_biome_id)

    def _mutate_biome_weather(self, biome_id: str):
        """
        Muta el clima de un bioma específico considerando:
        1. Sus `climate_weights` declarativos en `biomes.json`.
        2. La estación del año actual.
        3. Propagación espacial de frentes desde biomas vecinos en `self.topology`.
        """
        b_node = self.topology.biomes.get(biome_id)
        terrain = (getattr(b_node, "terrain_type", "") or "").lower()
        if biome_id == "subterraneo" or "subterraneo" in terrain or "caverna" in terrain:
            self.biome_weathers[biome_id] = "despejado"
            return

        season_id = self.season["id"]
        if b_node and b_node.climate_weights:
            archetype = dict(b_node.climate_weights)
        else:
            archetype = dict(self.BIOME_CLIMATE_ARCHETYPES.get(biome_id, self.DEFAULT_CLIMATE_WEIGHTS))

        is_cold_altitude = (
            biome_id in ("montana", "cantera", "tundra", "fiordos")
            or any(k in terrain for k in ("montana", "glaciar", "tundra", "fiordo", "alpino"))
            or (b_node is not None and b_node.temperature_offset <= -5.0)
        )
        is_arid_hot = (
            biome_id in ("desierto", "volcan", "ceniza", "canon")
            or any(k in terrain for k in ("arido", "dunas", "volcan", "ceniza", "igneo"))
            or (b_node is not None and b_node.temperature_offset >= 6.0)
        )

        # Ajustes estacionales
        if season_id == "invierno":
            archetype["nieve"] = archetype.get("nieve", 0) + (35 if is_cold_altitude else 10)
            archetype["despejado"] = max(5, archetype.get("despejado", 20) - 15)
            archetype["ola_calor"] = 0
        elif season_id == "verano":
            archetype["ola_calor"] = archetype.get("ola_calor", 0) + (30 if is_arid_hot else 10)
            archetype["despejado"] = archetype.get("despejado", 30) + 15
            archetype["nieve"] = 10 if is_cold_altitude else 0
        elif season_id == "otono":
            archetype["viento_fuerte"] = archetype.get("viento_fuerte", 10) + 20
            archetype["niebla"] = archetype.get("niebla", 10) + 20
            archetype["lluvia_suave"] = archetype.get("lluvia_suave", 10) + 15

        # PROPAGACIÓN ESPACIAL DE FRENTES sobre la topología activa del mundo
        neighbors = self.topology.get_adjacent_biomes(biome_id)
        for n_id in neighbors:
            n_weather = self.biome_weathers.get(n_id)
            if n_weather in ("tormenta", "nieve", "niebla", "viento_fuerte", "lluvia_suave"):
                if self._rng.random() < 0.35:
                    target_w = "nieve" if (is_cold_altitude and n_weather in ("lluvia_suave", "tormenta")) else n_weather
                    self.biome_weathers[biome_id] = target_w
                    return

        # Selección probabilística normal
        keys = [k for k in archetype.keys() if k in self.WEATHER_PRESETS]
        if not keys:
            keys = ["despejado", "parcial_nublado"]
        weights = [max(1, int(archetype.get(k, 1))) for k in keys]
        self.biome_weathers[biome_id] = self._rng.choices(keys, weights=weights, k=1)[0]

    def get_weather_for_biome(self, biome_id: Optional[str] = None) -> WeatherState:
        """Devuelve el objeto WeatherState correspondiente al clima actual de un bioma."""
        target_id = self._resolve_biome_id(biome_id)
        w_id = self.biome_weathers.get(target_id, "despejado")
        return self.WEATHER_PRESETS.get(w_id, self.WEATHER_PRESETS["despejado"])

    def get_atmospheric_state(self, biome_id: Optional[str] = None) -> Dict[str, Any]:
        """
        Devuelve el estado atmosférico integral:
        - Clima local del bioma consultado (o del `hub_biome_id` activo).
        - Mapa de climas y temperaturas de todos los `1..N` biomas activos.
        - Matriz de transitabilidad de los `0..E` pasos de `self.topology`.
        """
        target_id = self._resolve_biome_id(biome_id)
        w = self.get_weather_for_biome(target_id)
        temp = self.calculate_temperature(target_id)
        phase = self.time_phase

        all_biomes_state: Dict[str, Any] = {}
        for b_id, b_node in self.topology.biomes.items():
            b_w = self.get_weather_for_biome(b_id)
            b_temp = self.calculate_temperature(b_id)
            all_biomes_state[b_id] = {
                "id": b_id,
                "name": b_node.name,
                "short_name": b_node.short_name,
                "icon": b_node.icon,
                "color": b_node.color,
                "coords": b_node.coords_2d,
                "weather_id": b_w.id,
                "weather_name": b_w.name,
                "weather_icon": b_w.icon,
                "temperature": b_temp,
                "wind_kmh": b_w.wind_speed_kmh,
                "precipitation": b_w.precipitation,
                "description": b_w.description,
            }

        transit_info = self.topology.evaluate_transit_matrix(self.biome_weathers)

        return {
            "tick": self.tick,
            "time_str": self.formatted_time,
            "hour": self.hour,
            "minute": self.minute,
            "day": self.total_days,
            "year": self.year,
            "calendar_year": self.calendar_year,
            "formatted_calendar_year": self.formatted_calendar_year,
            "season": {
                "id": self.season["id"],
                "name": self.season["name"],
                "icon": self.season["icon"],
                "day": self.season_day,
                "total_days": self.season_total_days,
                "desc": self.season["description"],
            },
            "day_of_year": self.day_of_year,
            "days_in_year": self.days_per_year,
            "ticks_per_day": self.ticks_per_day,
            "phase": phase,
            "is_night": self.is_night,
            "local_biome": target_id,
            "hub_biome_id": self.hub_biome_id,
            "temperature_celsius": temp,
            "weather": {
                "id": w.id,
                "name": w.name,
                "icon": w.icon,
                "light_level": w.light_level,
                "precipitation": w.precipitation,
                "wind_kmh": w.wind_speed_kmh,
                "description": w.description,
            },
            "environment_headline": f"{self.season['icon']} {self.season['name']} (Día {self.season_day}/{self.season_total_days} • Año {self.year}) • {phase['icon']} {self.formatted_time} ({phase['name']}) • {w.icon} {w.name} ({temp:+.1f}°C)",
            "all_biomes": all_biomes_state,
            "transit_matrix": transit_info,
            "blocked_routes_count": transit_info["blocked_passes"],
        }
