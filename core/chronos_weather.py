# -*- coding: utf-8 -*-
"""
Módulo de Tiempo Atmosférico, Ciclo Circadiano y Microclimas por Bioma (core/chronos_weather.py) - v31.
Simula:
1. Ciclo Día / Noche continuo de 24 horas (horas, minutos, fases solares y lunares).
2. Año Real de 365 Días Astronómicos (4 Estaciones reales: Primavera 91d, Verano 92d, Otoño 91d, Invierno 91d).
3. Microclimas Espaciales Independientes para los 20 Biomas de Aethelgard:
   - Cada bioma calcula su propio clima, temperatura y viento de forma diferenciada.
   - Propagación Dinámica de Frentes Meteorológicos entre biomas vecinos en el grafo de proximidad.
   - Bloqueo físico de pasos y caminos inter-bioma según las condiciones del terreno.
4. Modificadores climáticos sobre la homeostasis, el estado afectivo (PAD) y las rutinas de los 200 NPCs.
"""
from dataclasses import dataclass, field
from typing import Dict, List, Any, Optional, Tuple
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
    Motor cronológico, circadiano y meteorológico espacial para Aethelgard.
    1 Tick = 15 minutos en el mundo simulado (2.5 minutos reales en escala 1x).
    96 Ticks = 1 Día completo de 24 horas (4 horas reales en escala 1x).
    365 Días = 1 Año Astronómico completo (Primavera 91d, Verano 92d, Otoño 91d, Invierno 91d).
    Escala de Tiempo Normal: 150 segundos reales por tick (14,400s = 4.0 horas reales por día).
    """
    REAL_SECONDS_PER_TICK_NORMAL: float = 150.0  # 96 ticks * 150s = 14,400s = 4h
    SIMULATED_MINUTES_PER_TICK: int = 15
    TICKS_PER_DAY: int = 96
    DAYS_PER_YEAR: int = 365

    SEASONS = [
        {"id": "primavera", "name": "Primavera", "icon": "🌸", "days": 91, "base_temp": 17.5, "daylight_hours": (6, 20), "description": "Brotan las flores en el valle; deshielos en las cumbres y siembra en las tierras altas."},
        {"id": "verano", "name": "Verano", "icon": "☀️", "days": 92, "base_temp": 28.0, "daylight_hours": (5, 21), "description": "Jornadas largas y calurosas; el trigo madura dorado y el agua escasea en el oasis."},
        {"id": "otono", "name": "Otoño", "icon": "🍂", "days": 91, "base_temp": 14.0, "daylight_hours": (7, 19), "description": "Viento racheado y hojas secas; cosecha de viñas, salazón de víveres y acopio de leña."},
        {"id": "invierno", "name": "Invierno", "icon": "❄️", "days": 91, "base_temp": 3.5, "daylight_hours": (8, 18), "description": "Nieve en las cumbres, heladas en el valle; noches gélidas y chimeneas siempre encendidas."}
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

    # Sesgos y arquetipos climáticos propios de cada bioma
    BIOME_CLIMATE_ARCHETYPES = {
        "valle": {"despejado": 35, "parcial_nublado": 30, "nublado": 15, "lluvia_suave": 15, "tormenta": 5},
        "granja": {"despejado": 40, "parcial_nublado": 30, "nublado": 12, "viento_fuerte": 10, "lluvia_suave": 8},
        "cantera": {"parcial_nublado": 30, "nublado": 25, "viento_fuerte": 20, "despejado": 15, "tormenta": 10},
        "montana": {"nieve": 45, "viento_fuerte": 25, "nublado": 15, "parcial_nublado": 10, "despejado": 5},
        "bosque": {"parcial_nublado": 25, "lluvia_suave": 25, "niebla": 20, "despejado": 20, "tormenta": 10},
        "pantano": {"niebla": 40, "lluvia_suave": 25, "nublado": 20, "parcial_nublado": 10, "tormenta": 5},
        "lago": {"despejado": 30, "parcial_nublado": 25, "niebla": 20, "lluvia_suave": 15, "tormenta": 10},
        "costa": {"viento_fuerte": 30, "despejado": 25, "parcial_nublado": 20, "tormenta": 15, "lluvia_suave": 10},
        "isla": {"despejado": 35, "viento_fuerte": 25, "parcial_nublado": 20, "tormenta": 15, "lluvia_suave": 5},
        "desierto": {"despejado": 45, "ola_calor": 30, "viento_fuerte": 20, "parcial_nublado": 5},
        "volcan": {"ola_calor": 35, "nublado": 30, "viento_fuerte": 20, "despejado": 15},
        "subterraneo": {"despejado": 90, "niebla": 10},
        # 8 Nuevos Biomas
        "fiordos": {"nieve": 35, "viento_fuerte": 30, "niebla": 20, "nublado": 10, "despejado": 5},
        "tundra": {"nieve": 40, "viento_fuerte": 25, "parcial_nublado": 20, "despejado": 15},
        "monolitos": {"niebla": 35, "parcial_nublado": 30, "tormenta": 20, "despejado": 15},
        "estepa": {"viento_fuerte": 45, "despejado": 30, "parcial_nublado": 20, "lluvia_suave": 5},
        "canon": {"despejado": 50, "viento_fuerte": 25, "ola_calor": 15, "parcial_nublado": 10},
        "ceniza": {"nublado": 40, "ola_calor": 30, "viento_fuerte": 20, "despejado": 10},
        "delta": {"lluvia_suave": 35, "niebla": 30, "parcial_nublado": 20, "tormenta": 15},
        "selva": {"lluvia_suave": 40, "tormenta": 30, "parcial_nublado": 20, "despejado": 10}
    }

    def __init__(self, start_tick: int = 0, start_year: int = 1200,
                 year_suffix: str = "d. C.",
                 custom_biomes: Optional[Dict[str, Any]] = None):
        self.tick = start_tick
        self.start_year = int(start_year)
        self.year_suffix = year_suffix
        self.custom_biomes: Optional[Dict[str, Any]] = custom_biomes
        self.biome_weathers: Dict[str, str] = {}
        self.biome_durations: Dict[str, int] = {}
        self._initialize_spatial_microclimates()

    def _initialize_spatial_microclimates(self):
        """Inicializa microclimas coherentes e independientes para los biomas del escenario activo."""
        initial_setup = {
            "valle": "despejado",
            "granja": "despejado",
            "cantera": "parcial_nublado",
            "montana": "nieve",
            "bosque": "parcial_nublado",
            "pantano": "niebla",
            "lago": "despejado",
            "costa": "despejado",
            "isla": "despejado",
            "desierto": "despejado",
            "volcan": "nublado",
            "subterraneo": "despejado"
        }
        biome_keys = list(self.custom_biomes.keys()) if self.custom_biomes else list(SpatialTopologyNetwork.BIOMES.keys())
        for b_id in biome_keys:
            init_w = initial_setup.get(b_id, "despejado")
            self.biome_weathers[b_id] = init_w
            self.biome_durations[b_id] = random.randint(12, 32)

    @property
    def current_weather_id(self) -> str:
        """Devuelve el clima del bioma principal de referencia."""
        if "valle" in self.biome_weathers:
            return self.biome_weathers["valle"]
        if self.biome_weathers:
            return next(iter(self.biome_weathers.values()))
        return "despejado"

    @property
    def calendar_year(self) -> int:
        """Año histórico de calendario de la época configurada (p. ej. 100 d. C., 1200, 2026)."""
        return self.start_year + (self.year - 1)

    @property
    def formatted_calendar_year(self) -> str:
        return f"{self.calendar_year} {self.year_suffix}".strip()

    @property
    def total_days(self) -> int:
        return (self.tick // 96) + 1

    @property
    def year(self) -> int:
        """El año dura exactamente 365 días como un año real."""
        return ((self.total_days - 1) // 365) + 1

    @property
    def day_of_year(self) -> int:
        """Día actual dentro del año astronómico (1 a 365)."""
        return ((self.total_days - 1) % 365) + 1

    @property
    def season_info(self) -> Dict[str, Any]:
        """Calcula la estación astronómica y el día dentro de la estación en el año de 365 días."""
        d = self.day_of_year
        accum = 0
        for idx, s in enumerate(self.SEASONS):
            if d <= accum + s["days"]:
                s_day = d - accum
                return {
                    "index": idx,
                    "season": s,
                    "day": s_day,
                    "total_days": s["days"]
                }
            accum += s["days"]
        return {
            "index": 3,
            "season": self.SEASONS[3],
            "day": 91,
            "total_days": 91
        }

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
        total_minutes = self.tick * 15
        return (total_minutes // 60) % 24

    @property
    def minute(self) -> int:
        return (self.tick * 15) % 60

    @property
    def formatted_time(self) -> str:
        return f"{self.hour:02d}:{self.minute:02d}"

    @property
    def time_phase(self) -> Dict[str, str]:
        h = self.hour
        if 5 <= h < 7:
            return {"id": "alba", "name": "Alba / Despertar", "icon": "🌅", "desc": "Primeras luces del alba; los gallos cantan y abren los obradores."}
        elif 7 <= h < 13:
            return {"id": "manana", "name": "Mañana Plena", "icon": "☀️", "desc": "Máxima actividad en mercados, canteras, campos y talleres artesanales."}
        elif 13 <= h < 15:
            return {"id": "mediodia", "name": "Mediodía & Comida", "icon": "🍲", "desc": "Pausa en las faenas para el almuerzo en tabernas, hogares y comedores."}
        elif 15 <= h < 19:
            return {"id": "tarde", "name": "Tarde Productiva", "icon": "🌤️", "desc": "Segunda jornada de trabajo, intercambios comerciales y estudio."}
        elif 19 <= h < 22:
            return {"id": "ocaso", "name": "Ocaso & Velada de Taberna", "icon": "🌆", "desc": "Cierre de talleres; calles concurridas, fuego en las posadas y tertulias."}
        else:
            return {"id": "noche", "name": "Noche & Reposo", "icon": "🌙", "desc": "Campanas de queda; la mayoría de vecinos duermen al abrigo de sus casas."}

    @property
    def is_night(self) -> bool:
        return self.hour >= 22 or self.hour < 6

    def calculate_temperature(self, biome_id: str = "valle") -> float:
        """Calcula la temperatura actual considerando estación, hora, bioma y clima local."""
        base = self.season["base_temp"]
        # Ciclo diurno: más cálido a las 14:00 (+5.5°C), más frío a las 05:00 (-5.5°C)
        h_rad = (self.hour - 14) * (2 * math.pi / 24)
        diurnal_variation = math.cos(h_rad) * 5.5

        # Modificadores térmicos por bioma
        biome_offsets = {
            "valle": 0.0,
            "cantera": -2.0,
            "granja": +0.5,
            "bosque": -2.5,
            "lago": -1.0,
            "costa": +1.5,
            "montana": -14.0,   # Cumbres glaciares
            "pantano": +1.5,    # Humedad bochornosa
            "desierto": +11.0,  # Extremo calor desértico diurno
            "volcan": +15.0,    # Calor magmático constante
            "subterraneo": -1.0,# Termostato cavernario estable (+14°C aprox)
            "isla": +2.0,       # Brisa marina cálida
            # 8 Nuevos Biomas
            "fiordos": -11.0,   # Frío alpino marítimo y vientos polares
            "tundra": -12.5,    # Taiga helada y permafrost
            "monolitos": -1.5,  # Valle místico fresco
            "estepa": +1.0,     # Praderas templadas con viento continuo
            "canon": +8.5,      # Cañón árido y sol abrasador
            "ceniza": +13.0,    # Suelo volcánico calcinado
            "delta": +2.5,      # Humedad salina subtropical
            "selva": +6.0       # Calor húmedo ecuatorial
        }
        b_off = biome_offsets.get(biome_id, 0.0)

        # Si es desierto de noche, la temperatura se desploma drásticamente
        if biome_id == "desierto" and self.is_night:
            b_off = -4.0

        w_id = self.biome_weathers.get(biome_id, "despejado")
        w_off = self.WEATHER_PRESETS.get(w_id, self.WEATHER_PRESETS["despejado"]).temperature_offset

        # En subterráneo la temperatura es casi constante (14-16°C)
        if biome_id == "subterraneo":
            return 14.5 + (0.5 if self.season_index in (1,) else -0.5)

        return round(base + diurnal_variation + b_off + w_off, 1)

    def advance_time(self, ticks: int = 1) -> Dict[str, Any]:
        """
        Avanza el tiempo y actualiza los microclimas independientes de cada bioma,
        calculando la propagación espacial de frentes meteorológicos por el grafo.
        """
        self.tick += max(1, ticks)
        step_ticks = max(1, ticks)

        # Actualizar duración y mutación climática de cada bioma individual
        for b_id in SpatialTopologyNetwork.BIOMES:
            self.biome_durations[b_id] = self.biome_durations.get(b_id, 16) - step_ticks
            if self.biome_durations[b_id] <= 0:
                self._mutate_biome_weather(b_id)
                self.biome_durations[b_id] = random.randint(16, 40) # 4 a 10 horas

        return self.get_atmospheric_state("valle")

    def _mutate_biome_weather(self, biome_id: str):
        """
        Muta el clima de un bioma específico considerando:
        1. Su arquetipo orográfico local.
        2. La estación del año actual.
        3. Frentes Meteorológicos Vecinos (propagación espacial a través del grafo de adyacencia).
        """
        if biome_id == "subterraneo":
            self.biome_weathers[biome_id] = "despejado" # Estable
            return

        season_id = self.season["id"]
        archetype = dict(self.BIOME_CLIMATE_ARCHETYPES.get(biome_id, {"despejado": 50, "parcial_nublado": 50}))

        # Ajustes estacionales
        if season_id == "invierno":
            archetype["nieve"] = archetype.get("nieve", 0) + (35 if biome_id in ("montana", "cantera", "valle") else 10)
            archetype["despejado"] = max(5, archetype.get("despejado", 20) - 15)
            archetype["ola_calor"] = 0
        elif season_id == "verano":
            archetype["ola_calor"] = archetype.get("ola_calor", 0) + (30 if biome_id in ("desierto", "volcan", "granja") else 10)
            archetype["despejado"] = archetype.get("despejado", 30) + 15
            archetype["nieve"] = 0 if biome_id != "montana" else 10
        elif season_id == "otono":
            archetype["viento_fuerte"] = archetype.get("viento_fuerte", 10) + 20
            archetype["niebla"] = archetype.get("niebla", 10) + 20
            archetype["lluvia_suave"] = archetype.get("lluvia_suave", 10) + 15

        # PROPAGACIÓN ESPACIAL DE FRENTES: Consultar a biomas vecinos en el grafo
        neighbors = SpatialTopologyNetwork.get_adjacent_biomes(biome_id)
        for n_id in neighbors:
            n_weather = self.biome_weathers.get(n_id)
            if n_weather in ("tormenta", "nieve", "niebla", "viento_fuerte", "lluvia_suave"):
                # Si un vecino sufre un temporal, hay un 35% de probabilidad de que el frente se expanda
                if random.random() < 0.35:
                    # En montaña la lluvia vecina se convierte en nieve
                    target_w = "nieve" if (biome_id == "montana" and n_weather in ("lluvia_suave", "tormenta")) else n_weather
                    self.biome_weathers[biome_id] = target_w
                    return

        # Selección probabilística normal
        keys = list(archetype.keys())
        weights = [max(1, v) for v in archetype.values()]
        self.biome_weathers[biome_id] = random.choices(keys, weights=weights, k=1)[0]

    def get_weather_for_biome(self, biome_id: str = "valle") -> WeatherState:
        """Devuelve el objeto WeatherState correspondiente al clima actual de un bioma."""
        w_id = self.biome_weathers.get(biome_id, "despejado")
        return self.WEATHER_PRESETS.get(w_id, self.WEATHER_PRESETS["despejado"])

    def get_atmospheric_state(self, biome_id: str = "valle") -> Dict[str, Any]:
        """
        Devuelve el estado atmosférico integral:
        - Clima local del bioma consultado.
        - Mapa de climas y temperaturas de los 20 biomas en tiempo real.
        - Matriz de transitabilidad y pasos cortados por el clima.
        """
        w = self.get_weather_for_biome(biome_id)
        temp = self.calculate_temperature(biome_id)
        phase = self.time_phase

        # Construir matriz de climas de todos los biomas activos (escenario personalizado o Aethelgard)
        all_biomes_state: Dict[str, Any] = {}
        active_biomes = self.custom_biomes if self.custom_biomes else SpatialTopologyNetwork.BIOMES
        for b_id, b_node in active_biomes.items():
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
                "description": b_w.description
            }

        # Matriz de transitabilidad entre biomas
        transit_info = SpatialTopologyNetwork.evaluate_transit_matrix(self.biome_weathers)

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
                "desc": self.season["description"]
            },
            "day_of_year": self.day_of_year,
            "days_in_year": 365,
            "phase": phase,
            "is_night": self.is_night,
            "local_biome": biome_id,
            "temperature_celsius": temp,
            "weather": {
                "id": w.id,
                "name": w.name,
                "icon": w.icon,
                "light_level": w.light_level,
                "precipitation": w.precipitation,
                "wind_kmh": w.wind_speed_kmh,
                "description": w.description
            },
            "environment_headline": f"{self.season['icon']} {self.season['name']} (Día {self.season_day}/{self.season_total_days} • Año {self.year}) • {phase['icon']} {self.formatted_time} ({phase['name']}) • {w.icon} {w.name} ({temp:+.1f}°C)",
            "all_biomes": all_biomes_state,
            "transit_matrix": transit_info,
            "blocked_routes_count": transit_info["blocked_passes"]
        }
