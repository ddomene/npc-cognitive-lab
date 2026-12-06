"""
Módulo de Topología Espacial, Red de Conexión de Biomas y Rutas (core/spatial_topology.py) - Versión 33.
Modela el mundo de Aethelgard como un grafo espacial de 20 Biomas y 30 Pasos transitables con:
1. Nodos de Bioma con coordenadas 2D, terreno, microclimas, refugios y descripciones.
2. Pasos y Caminos inter-bioma (Calzadas, Pasos de montaña, Vados, Canales náuticos, Pozos mineros).
3. Reglas físicas de transitabilidad (bloqueo por nevasca, tormenta, oleaje violento, ola de calor o niebla).
4. Algoritmo BFS para hallar rutas seguras o aconsejar refugio inmediato si el paso está cortado.
"""
from dataclasses import dataclass, field
from typing import Dict, List, Any, Optional, Tuple

@dataclass
class BiomeNode:
    id: str
    name: str
    short_name: str
    icon: str
    coords_2d: Dict[str, int]
    color: str
    description: str
    refuge_location_id: str
    refuge_name: str
    terrain_type: str

@dataclass
class SpatialPass:
    id: str
    from_biome: str
    to_biome: str
    name: str
    pass_type: str        # 'road', 'high_mountain_pass', 'forest_trail', 'wetland_ford', 'maritime_channel', 'mine_shaft'
    distance_km: float
    blocked_by: List[str] # Lista de IDs de clima que cierran el paso: ['nieve', 'tormenta', 'viento_fuerte', 'niebla', 'ola_calor']
    hazard_narrative: str

class SpatialTopologyNetwork:
    """
    Grafo espacial de adyacencia de los 20 Biomas de Aethelgard.
    Calcula accesibilidad en tiempo real según el clima dinámico local de cada bioma.
    """

    # 20 Biomas del Mundo
    BIOMES: Dict[str, BiomeNode] = {
        "valle": BiomeNode(
            id="valle",
            name="Poblado del Valle (Oakhaven)",
            short_name="Valle de Oakhaven",
            icon="🌿",
            coords_2d={"x": 460, "y": 340},
            color="#10b981",
            description="Centro neurálgico del valle; praderas templadas, molinos y taberna comunal.",
            refuge_location_id="taberna_el_roble",
            refuge_name="Taberna El Roble",
            terrain_type="pradera_templada"
        ),
        "granja": BiomeNode(
            id="granja",
            name="Granja y Trigales de Tierras Altas",
            short_name="Tierras Altas",
            icon="🌾",
            coords_2d={"x": 700, "y": 290},
            color="#eab308",
            description="Colinas de cereal dorado, molinos de viento y pastos de mulas comunales.",
            refuge_location_id="casa_thorne",
            refuge_name="Caserío Familiar de los Thorne",
            terrain_type="cultivo_tierras_altas"
        ),
        "cantera": BiomeNode(
            id="cantera",
            name="Cantera y Minas de Peña Gris",
            short_name="Peña Gris",
            icon="⛏️",
            coords_2d={"x": 420, "y": 210},
            color="#94a3b8",
            description="Frente escarpado de granito, talleres de sillería y galerías de hierro.",
            refuge_location_id="barracones_mineros",
            refuge_name="Barracones de Canteros",
            terrain_type="roca_canteria"
        ),
        "montana": BiomeNode(
            id="montana",
            name="Cumbres Nevadas y Picos de Vientofrío",
            short_name="Picos de Vientofrío",
            icon="❄️",
            coords_2d={"x": 300, "y": 90},
            color="#38bdf8",
            description="Cumbres alpinas de roca y hielo perpetuo; pasos de montaña peligrosos y ventisca.",
            refuge_location_id="refugio_frostborn",
            refuge_name="Chalet Solariego de los Frostborn",
            terrain_type="alta_montana_glaciar"
        ),
        "bosque": BiomeNode(
            id="bosque",
            name="Bosque de Robles de Sombraverde",
            short_name="Sombraverde",
            icon="🌲",
            coords_2d={"x": 220, "y": 290},
            color="#059669",
            description="Arboleda cerrada de tejos y robles milenarios; aserraderos y sendas de caza.",
            refuge_location_id="cabana_ravenwood",
            refuge_name="Cabaña Refugio de los Ravenwood",
            terrain_type="bosque_caducifolio"
        ),
        "pantano": BiomeNode(
            id="pantano",
            name="Ciénaga de las Nieblas y Aguasestancadas",
            short_name="Ciénaga Nieblas",
            icon="🌫️",
            coords_2d={"x": 190, "y": 490},
            color="#65a30d",
            description="Humedales pantanosos ricos en turba, juncos y niebla perpetua traicionera.",
            refuge_location_id="palafito_morla",
            refuge_name="Palafito Familiar de los Morla",
            terrain_type="humedal_turboso"
        ),
        "lago": BiomeNode(
            id="lago",
            name="Río Serpenteante y Humedales de Lago Espejo",
            short_name="Lago Espejo",
            icon="💧",
            coords_2d={"x": 420, "y": 480},
            color="#06b6d4",
            description="Cuenca fluvial cristalina, muelles de pescadores y albercas de lirios.",
            refuge_location_id="cofradia_pescadores",
            refuge_name="Cofradía de Pescadores del Lago",
            terrain_type="fluvial_lacustre"
        ),
        "costa": BiomeNode(
            id="costa",
            name="Costa y Ciudadela de Bahiagris",
            short_name="Costa Bahiagris",
            icon="⚓",
            coords_2d={"x": 460, "y": 640},
            color="#2563eb",
            description="Puerto marítimo amurallado, lonjas de pescado, astilleros y almacenes fiscales.",
            refuge_location_id="almacenes_aduaneros",
            refuge_name="Almacenes Portuarios y Aduana Fiscal",
            terrain_type="maritimo_costero"
        ),
        "isla": BiomeNode(
            id="isla",
            name="Archipiélago de Coral y Calas del Naufragio",
            short_name="Archipiélago Coral",
            icon="🏝️",
            coords_2d={"x": 660, "y": 650},
            color="#0ea5e9",
            description="Islotes de arena blanca, barreras de coral y faro marítimo de ultramar.",
            refuge_location_id="torre_faro_coral",
            refuge_name="Torre del Faro de Coral",
            terrain_type="insular_arrecifes"
        ),
        "desierto": BiomeNode(
            id="desierto",
            name="Dunas de Sílice y Oasis de Terracota",
            short_name="Dunas de Sílice",
            icon="🏜️",
            coords_2d={"x": 780, "y": 390},
            color="#d97706",
            description="Extensiones de arena dorada, hornos de vidrio soplado y oasis caravanero.",
            refuge_location_id="casa_alkhatib",
            refuge_name="Casa del Patio de los Al-Khatib",
            terrain_type="arido_dunas"
        ),
        "volcan": BiomeNode(
            id="volcan",
            name="Faldas Volcánicas y Caldera de Obsidiana",
            short_name="Caldera Obsidiana",
            icon="🌋",
            coords_2d={"x": 820, "y": 560},
            color="#dc2626",
            description="Rocas de basalto negro, fumarolas de azufre y fraguas de fundición pesada.",
            refuge_location_id="gran_fundicion_volcan",
            refuge_name="Gran Fundición de Altos Hornos",
            terrain_type="igneo_volcanico"
        ),
        "subterraneo": BiomeNode(
            id="subterraneo",
            name="Galerías Abisales y Cavernas de Cristal",
            short_name="Galerías Abisales",
            icon="💎",
            coords_2d={"x": 640, "y": 140},
            color="#a855f7",
            description="Cavernas de amatista luminiscente, esporas fosforescentes y ríos sin sol.",
            refuge_location_id="refugio_minero_profundo",
            refuge_name="Pabellón de Mineros de Profundidad",
            terrain_type="subterraneo_cavernario"
        ),
        # 8 Nuevos Biomas
        "fiordos": BiomeNode(
            id="fiordos",
            name="Fiordos Glaciares del Norte",
            short_name="Fiordos Glaciares",
            icon="⚓",
            coords_2d={"x": 120, "y": 100},
            color="#38bdf8",
            description="Canales marinos encajados entre acantilados de hielo, pesca ártica y drakkars.",
            refuge_location_id="puerto_fiordos",
            refuge_name="Dársena de Drakkars de Viento Ártico",
            terrain_type="fiordos_glaciares"
        ),
        "tundra": BiomeNode(
            id="tundra",
            name="Tundra Ártica y Taiga Boreal",
            short_name="Tundra y Taiga",
            icon="🌲",
            coords_2d={"x": 500, "y": 70},
            color="#7dd3fc",
            description="Bosques de abetos escarchados, permafrost y asentamientos de cazadores polares.",
            refuge_location_id="campamento_taiga",
            refuge_name="Refugio de Tramperos de la Taiga Boreal",
            terrain_type="tundra_permafrost"
        ),
        "monolitos": BiomeNode(
            id="monolitos",
            name="Valle Místico de los Monolitos",
            short_name="Valle Monolitos",
            icon="🔮",
            coords_2d={"x": 840, "y": 90},
            color="#8b5cf6",
            description="Menhires rúnicos ancestrales, fallas de energía telúrica y cielos de auroras.",
            refuge_location_id="santuario_monolitos",
            refuge_name="Círculo Arcano de Menhires y Runas",
            terrain_type="valle_monolitos_arcano"
        ),
        "estepa": BiomeNode(
            id="estepa",
            name="Estepas de Vientolimpio",
            short_name="Estepas Vientolimpio",
            icon="🐎",
            coords_2d={"x": 930, "y": 240},
            color="#a3e635",
            description="Llanuras interminables de pasto, campamentos nómadas y cría de caballos veloces.",
            refuge_location_id="campamento_nomada_yurtas",
            refuge_name="Poblado de Yurtas de Vientolimpio",
            terrain_type="estepa_pastizales"
        ),
        "canon": BiomeNode(
            id="canon",
            name="Cañón Rojo y Meseta Escarpada",
            short_name="Cañón Rojo",
            icon="🏜️",
            coords_2d={"x": 970, "y": 410},
            color="#ea580c",
            description="Desfiladeros de arenisca roja, puentes colgantes sobre el vacío y alfarería de barro cocido.",
            refuge_location_id="poblado_meseta_roja",
            refuge_name="Pueblo Colgado del Cañón Rojo",
            terrain_type="canon_arenisca_roja"
        ),
        "ceniza": BiomeNode(
            id="ceniza",
            name="Tierras Yermas de Ceniza y Basalto",
            short_name="Tierras de Ceniza",
            icon="🌋",
            coords_2d={"x": 980, "y": 590},
            color="#71717a",
            description="Suelo calcinado, fumarolas sulfurosas, yacimientos de obsidiana y fortín minero.",
            refuge_location_id="fortaleza_basalto_ceniza",
            refuge_name="Fortín de Piedra Negra y Carbonera",
            terrain_type="tierras_ceniza_basalto"
        ),
        "delta": BiomeNode(
            id="delta",
            name="Manglares y Marisma del Delta Salino",
            short_name="Delta Salino",
            icon="🦀",
            coords_2d={"x": 280, "y": 640},
            color="#0d9488",
            description="Canales de marea entre raíces aéreas de manglar, pesca de cangrejos y palafitos.",
            refuge_location_id="aldea_palafitos_delta",
            refuge_name="Muelle Comunal de los Pescadores de Marea",
            terrain_type="manglares_delta_salino"
        ),
        "selva": BiomeNode(
            id="selva",
            name="Selva Tropical y Ruinas del Dosel",
            short_name="Selva del Dosel",
            icon="🌴",
            coords_2d={"x": 110, "y": 660},
            color="#15803d",
            description="Vegetación exuberante, templos de piedra verde devorados por lianas y cascadas.",
            refuge_location_id="campamento_arqueologia_selva",
            refuge_name="Avanzada de Exploradores del Dosel",
            terrain_type="selva_tropical_dosel"
        )
    }

    # Red de 30 Pasos y Caminos entre los 20 Biomas
    PASSES: List[SpatialPass] = [
        # Valle <-> Vecinos
        SpatialPass("pass_valle_granja", "valle", "granja", "Camino Real del Grano", "road", 3.5,
                    ["tormenta"], "El camino de carretas está anegado por el fango y relámpagos."),
        SpatialPass("pass_valle_cantera", "valle", "cantera", "Camino de las Carretas de Piedra", "road", 4.2,
                    ["tormenta", "niebla"], "Desprendimientos de grava y visibilidad nula en la subida a la cantera."),
        SpatialPass("pass_valle_bosque", "valle", "bosque", "Linde Fluvial de Sombraverde", "forest_trail", 4.0,
                    ["tormenta", "niebla"], "Ramas caídas y niebla cerrada ocultan los hitos del sendero forestal."),
        SpatialPass("pass_valle_lago", "valle", "lago", "Senda del Molinero del Valle", "road", 3.8,
                    ["tormenta"], "Crecida del arroyo cubre el vado del camino fluvial."),

        # Cantera & Montaña
        SpatialPass("pass_cantera_montana", "cantera", "montana", "Paso del Glaciar de Vientofrío", "high_mountain_pass", 6.5,
                    ["nieve", "tormenta", "viento_fuerte"], "Ventisca gélida y aludes de nieve bloquean totalmente el puerto de montaña."),
        SpatialPass("pass_bosque_montana", "bosque", "montana", "Paso Alto de las Cumbres", "high_mountain_pass", 7.2,
                    ["nieve", "tormenta", "viento_fuerte"], "Grietas de hielo ocultas por la nevasca y viento polar intransitable."),

        # Bosque & Humedales
        SpatialPass("pass_bosque_pantano", "bosque", "pantano", "Ruta de la Marisma Sombría", "forest_trail", 5.0,
                    ["niebla", "tormenta"], "Brumas espesas desorientan a los caminantes en las pozas traicioneras."),
        SpatialPass("pass_pantano_lago", "pantano", "lago", "Vado Cenagoso de los Juncos", "wetland_ford", 4.5,
                    ["niebla", "tormenta", "lluvia_suave"], "El vado fluvial se desborda y el agua cubre los postes de cruce."),

        # Lago & Costa
        SpatialPass("pass_lago_costa", "lago", "costa", "Estuario Fluvial de Salazones", "road", 5.8,
                    ["tormenta"], "Fuertes marejadas y viento impiden el avance de carretas hacia Bahiagris."),
        SpatialPass("pass_costa_isla", "costa", "isla", "Ruta Náutica de Ultramar", "maritime_channel", 8.0,
                    ["tormenta", "viento_fuerte"], "Mar embravecida con olas de cuatro metros prohíbe el zarpe de goletas."),
        SpatialPass("pass_costa_volcan", "costa", "volcan", "Garganta Ígnea de la Costa", "road", 6.2,
                    ["ola_calor", "tormenta"], "Vaho tóxico y calor abrasador emanando de las fallas costeras."),

        # Granja, Desierto, Volcan & Minas Subterráneas
        SpatialPass("pass_granja_desierto", "granja", "desierto", "Cañada Seca de los Pastores", "road", 6.0,
                    ["viento_fuerte", "ola_calor"], "Tempestad violenta de arena de sílice ciega los caminos hacia el oasis."),
        SpatialPass("pass_desierto_volcan", "desierto", "volcan", "Paso de la Escoria y Dunas", "road", 5.5,
                    ["ola_calor", "viento_fuerte"], "Vientos abrasadores e insolación extrema en el paso de basalto."),
        SpatialPass("pass_cantera_subterraneo", "cantera", "subterraneo", "Boca de la Mina Abisal", "mine_shaft", 3.0,
                    ["tormenta"], "Infiltración masiva de agua freática obliga a cerrar los pozos de bajada."),
        SpatialPass("pass_volcan_subterraneo", "volcan", "subterraneo", "Conducto Magmático Extinto", "mine_shaft", 4.0,
                    ["ola_calor"], "Fumarolas sulfurosas asfixiantes en los túneles inferiores."),

        # Nuevos Pasos de la Expansión (Norte Glaciar & Taiga)
        SpatialPass("pass_montana_fiordos", "montana", "fiordos", "Paso Glaciar del Fiordo", "high_mountain_pass", 5.5,
                    ["nieve", "viento_fuerte", "tormenta"], "Ventiscas árticas y bloques de hielo desprendidos bloquean el paso marítimo."),
        SpatialPass("pass_fiordos_tundra", "fiordos", "tundra", "Ruta Costera del Permafrost", "maritime_channel", 6.0,
                    ["nieve", "viento_fuerte", "tormenta"], "Banquisa de hielo flotante impide la navegación entre los fiordos y la taiga."),
        SpatialPass("pass_cantera_tundra", "cantera", "tundra", "Sendero de la Taiga Blanca", "road", 4.8,
                    ["nieve", "viento_fuerte"], "Nieve acumulada de metro y medio corta el tránsito de carretas hacia la taiga."),
        SpatialPass("pass_tundra_monolitos", "tundra", "monolitos", "Calzada Rúnica del Norte", "road", 5.2,
                    ["niebla", "nieve"], "Ventisca blanca ciega el camino rúnico entre los bosques de abetos y los menhires."),
        SpatialPass("pass_subterraneo_monolitos", "subterraneo", "monolitos", "Falla Arcana Subterránea", "mine_shaft", 3.8,
                    ["tormenta"], "Resonancias magnéticas inestables hacen peligroso el túnel de cristal."),

        # Nuevos Pasos Orientales (Estepa, Cañón, Ceniza)
        SpatialPass("pass_granja_estepa", "granja", "estepa", "Camino Pastoril de Vientolimpio", "road", 4.0,
                    ["viento_fuerte", "tormenta"], "Vendaval huracanado derriba cercados e impide el avance de monturas."),
        SpatialPass("pass_monolitos_estepa", "monolitos", "estepa", "Rambla de los Estandartes", "road", 5.6,
                    ["viento_fuerte", "niebla"], "Polvareda y niebla arremolinada desorientan a las caravanas nómadas."),
        SpatialPass("pass_estepa_canon", "estepa", "canon", "Desfiladero de la Meseta Roja", "high_mountain_pass", 4.8,
                    ["viento_fuerte", "tormenta"], "Corrientes de aire en el cañón amenazan con despeñar carretas al vacío."),
        SpatialPass("pass_desierto_canon", "desierto", "canon", "Paso de la Garganta Escarlata", "road", 4.2,
                    ["viento_fuerte", "ola_calor"], "Tempestad de polvo rojizo y bochorno cierran el acceso al cañón."),
        SpatialPass("pass_volcan_ceniza", "volcan", "ceniza", "Ruta de la Escoria y Ceniza", "road", 4.5,
                    ["ola_calor", "viento_fuerte"], "Lluvia de ceniza volcánica caliente y visibilidad nula cortan el camino."),
        SpatialPass("pass_canon_ceniza", "canon", "ceniza", "Garganta de Basalto Negro", "high_mountain_pass", 5.0,
                    ["ola_calor", "viento_fuerte"], "Grietas térmicas abiertas en el suelo impiden el cruce seguro."),

        # Nuevos Pasos del Sudoeste (Delta, Selva, Mares Cálidos)
        SpatialPass("pass_pantano_delta", "pantano", "delta", "Canales de los Manglares Bajos", "wetland_ford", 4.5,
                    ["niebla", "tormenta", "lluvia_suave"], "Pleamar y lodo profundo cubren las pasarelas de paso."),
        SpatialPass("pass_delta_costa", "delta", "costa", "Boca del Estuario Salino", "maritime_channel", 3.8,
                    ["tormenta", "viento_fuerte"], "Corrientes violentas en la desembocadura impiden el cruce de barcazas."),
        SpatialPass("pass_delta_selva", "delta", "selva", "Río de las Lianas y Selva", "forest_trail", 4.2,
                    ["tormenta", "lluvia_suave"], "Crecida súbita del río selvático arrastra troncos y lodo."),
        SpatialPass("pass_selva_isla", "selva", "isla", "Estrecho del Coral Esmeralda", "maritime_channel", 7.5,
                    ["tormenta", "viento_fuerte"], "Oleaje tropical violento prohíbe el paso de canoas y faluchos.")
    ]

    @classmethod
    def get_pass_between(cls, biome_a: str, biome_b: str) -> Optional[SpatialPass]:
        """Encuentra el paso que conecta directamente dos biomas adyacentes."""
        for p in cls.PASSES:
            if (p.from_biome == biome_a and p.to_biome == biome_b) or \
               (p.from_biome == biome_b and p.to_biome == biome_a):
                return p
        return None

    @classmethod
    def get_adjacent_biomes(cls, biome_id: str) -> List[str]:
        """Devuelve la lista de biomas vecinos conectados con carreteras o pasos."""
        neighbors = set()
        for p in cls.PASSES:
            if p.from_biome == biome_id:
                neighbors.add(p.to_biome)
            elif p.to_biome == biome_id:
                neighbors.add(p.from_biome)
        return list(neighbors)

    @classmethod
    def check_pass_transit(cls, sp_pass: SpatialPass, weather_a: str, weather_b: str) -> Tuple[bool, Optional[str]]:
        """
        Determina si un paso específico está transitable o cerrado por temporal.
        Devuelve (is_open: bool, reason: Optional[str]).
        """
        for bad_weather in sp_pass.blocked_by:
            if weather_a == bad_weather or weather_b == bad_weather:
                return False, f"El paso '{sp_pass.name}' está INTRANSITABLE debido a {bad_weather} ({sp_pass.hazard_narrative})"
        return True, None

    @classmethod
    def evaluate_transit_matrix(cls, biome_weathers: Dict[str, str]) -> Dict[str, Any]:
        return cls.evaluate_all_passes(biome_weathers)

    @classmethod
    def evaluate_all_passes(cls, biome_weathers: Dict[str, str]) -> Dict[str, Any]:
        """
        Calcula el estado en tiempo real de todos los pasos entre biomas.
        Devuelve el grafo con el estado de cada camino (abierto / cortado).
        """
        passes_status = []
        blocked_passes_count = 0

        for p in cls.PASSES:
            w_a = biome_weathers.get(p.from_biome, "despejado")
            w_b = biome_weathers.get(p.to_biome, "despejado")
            is_open, block_reason = cls.check_pass_transit(p, w_a, w_b)

            if not is_open:
                blocked_passes_count += 1

            passes_status.append({
                "id": p.id,
                "name": p.name,
                "from_biome": p.from_biome,
                "to_biome": p.to_biome,
                "from_coords": cls.BIOMES[p.from_biome].coords_2d,
                "to_coords": cls.BIOMES[p.to_biome].coords_2d,
                "pass_type": p.pass_type,
                "distance_km": p.distance_km,
                "is_open": is_open,
                "block_reason": block_reason,
                "weather_a": w_a,
                "weather_b": w_b
            })

        return {
            "total_passes": len(cls.PASSES),
            "open_passes": len(cls.PASSES) - blocked_passes_count,
            "blocked_passes": blocked_passes_count,
            "passes": passes_status
        }

    @classmethod
    def find_travel_route(cls, from_biome: str, to_biome: str, biome_weathers: Dict[str, str],
                          weather_resilience: float = 0.0) -> Dict[str, Any]:
        """
        Determina si un NPC o jugador puede viajar entre dos biomas.
        Si from_biome == to_biome, el movimiento local DENTRO del bioma está SIEMPRE permitido.
        Si `weather_resilience >= 0.70` (épocas con transporte urbano/ferroviario/orbital moderno),
        la infraestructura supera temporales ordinarios y mantiene el tránsito abierto.
        """
        if from_biome == to_biome:
            return {
                "can_travel": True,
                "is_local": True,
                "route": [from_biome],
                "message": "Desplazamiento local permitido dentro del mismo bioma."
            }

        if weather_resilience >= 0.70:
            return {
                "can_travel": True,
                "is_local": False,
                "infrastructure_resilient": True,
                "route": [from_biome, to_biome],
                "steps_count": 1,
                "message": f"Tránsito garantizado por infraestructura de alta resiliencia climática ({int(weather_resilience * 100)}%).",
            }

        # Si el escenario utiliza biomas personalizados fuera del catálogo Aethelgard, evaluar ambos extremos
        if from_biome not in cls.BIOMES or to_biome not in cls.BIOMES:
            w_from = biome_weathers.get(from_biome, "despejado")
            w_to = biome_weathers.get(to_biome, "despejado")
            if w_from == "tormenta" and w_to == "tormenta":
                return {
                    "can_travel": False,
                    "is_local": False,
                    "route": None,
                    "blocked_reason": "Tormenta severa simultánea en origen y destino.",
                    "recommended_refuge_id": None,
                    "recommended_refuge_name": from_biome,
                    "message": "⛔ VIAJE IMPOSIBLE: Tormenta severa simultánea en origen y destino.",
                }
            return {
                "can_travel": True,
                "is_local": False,
                "route": [from_biome, to_biome],
                "steps_count": 1,
                "message": f"Ruta despejada entre {from_biome} y {to_biome}.",
            }

        # Búsqueda en anchura (BFS) del camino más corto con pasos abiertos
        queue = [[from_biome]]
        visited = {from_biome}
        blocked_exits = []

        while queue:
            path = queue.pop(0)
            current = path[-1]

            if current == to_biome:
                return {
                    "can_travel": True,
                    "is_local": False,
                    "route": path,
                    "steps_count": len(path) - 1,
                    "message": f"Ruta despejada a través de: {' ➔ '.join([cls.BIOMES[b].name for b in path])}"
                }

            for neighbor in cls.get_adjacent_biomes(current):
                sp_pass = cls.get_pass_between(current, neighbor)
                if not sp_pass:
                    continue

                w_curr = biome_weathers.get(current, "despejado")
                w_next = biome_weathers.get(neighbor, "despejado")
                is_open, reason = cls.check_pass_transit(sp_pass, w_curr, w_next)

                if is_open:
                    if neighbor not in visited:
                        visited.add(neighbor)
                        queue.append(path + [neighbor])
                else:
                    blocked_exits.append({
                        "pass_name": sp_pass.name,
                        "from_biome": current,
                        "target_biome": neighbor,
                        "reason": reason
                    })

        # Si no hay camino abierto, devolver el refugio recomendado en el bioma actual
        refuge_id = cls.BIOMES.get(from_biome, cls.BIOMES["valle"]).refuge_location_id
        refuge_name = cls.BIOMES.get(from_biome, cls.BIOMES["valle"]).refuge_name

        primary_reason = blocked_exits[0]["reason"] if blocked_exits else "Los caminos están cerrados por condiciones climáticas adversas."
        return {
            "can_travel": False,
            "is_local": False,
            "route": None,
            "blocked_reason": primary_reason,
            "blocked_exits": blocked_exits,
            "recommended_refuge_id": refuge_id,
            "recommended_refuge_name": refuge_name,
            "message": f"⛔ VIAJE IMPOSIBLE: {primary_reason} Se aconseja tomar refugio en '{refuge_name}'."
        }
