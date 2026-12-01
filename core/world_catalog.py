# -*- coding: utf-8 -*-
"""
Catálogo Maestro del Mundo Vivo de Aethelgard (v33).
Contiene:
- 20 Biomas / Regiones completas.
- 160 Salas / Ubicaciones detalladas con regímenes de acceso, acústica y capacidad.
- Población Completa de EXACTAMENTE 200 NPCs Orgánicos con linajes, casas familiares,
  centros de trabajo/estudio, estados afectivos PAD, valores y horarios (diurnos/nocturnos).
- 100 Solares Edificables distribuidos y balanceados en los biomas.
"""
from dataclasses import dataclass, field
from typing import Dict, List, Any, Optional

@dataclass
class LocationSpace:
    id: str
    name: str
    region: str
    space_type: str  # 'public', 'commercial', 'private'
    owner_npc: Optional[str] = None
    description: str = ""
    capacity: int = 35
    occupants: List[str] = field(default_factory=list)
    is_locked: bool = False

@dataclass
class BuildablePlot:
    id: str
    name: str
    region: str
    area_m2: int
    required_wood: int
    required_stone: int
    current_wood: int = 0
    current_stone: int = 0
    is_constructed: bool = False
    building_name: Optional[str] = None
    builder_id: Optional[str] = None

# 20 Biomas / Regiones
REGIONS = [
    {
        "id": "valle",
        "name": "Poblado del Valle (Oakhaven)",
        "bioma": "Pradera y colinas templadas"
    },
    {
        "id": "cantera",
        "name": "Cantera y Minas de Peña Gris",
        "bioma": "Montaña rocosa y granito"
    },
    {
        "id": "granja",
        "name": "Granja y Trigales de Tierras Altas",
        "bioma": "Campos de cultivo y molinos"
    },
    {
        "id": "bosque",
        "name": "Bosque de Robles de Sombraverde",
        "bioma": "Arboleda densa y aserraderos"
    },
    {
        "id": "lago",
        "name": "Río Serpenteante y Humedales de Lago Espejo",
        "bioma": "Humedal fluvial y orillas"
    },
    {
        "id": "costa",
        "name": "Costa y Ciudadela de Bahiagris",
        "bioma": "Marítimo portuario y aduanas"
    },
    {
        "id": "montana",
        "name": "Cumbres Nevadas y Picos de Vientofrío",
        "bioma": "Alpino, risco y glaciares"
    },
    {
        "id": "pantano",
        "name": "Ciénaga de las Nieblas y Aguasestancadas",
        "bioma": "Marisma sombría y turba"
    },
    {
        "id": "desierto",
        "name": "Dunas de Sílice y Oasis de Terracota",
        "bioma": "Árido, dunas y caravanero"
    },
    {
        "id": "volcan",
        "name": "Faldas Volcánicas y Caldera de Obsidiana",
        "bioma": "Ígneo, basalto y fragua pesada"
    },
    {
        "id": "subterraneo",
        "name": "Galerías Abisales y Cavernas de Cristal",
        "bioma": "Subterráneo y bioluminiscente"
    },
    {
        "id": "isla",
        "name": "Archipiélago de Coral y Calas del Naufragio",
        "bioma": "Insular, arrecifes y calas"
    },
    {
        "id": "fiordos",
        "name": "Fiordos Glaciares del Norte",
        "bioma": "Entrantes marinos, riscos de hielo y aguas árticas"
    },
    {
        "id": "tundra",
        "name": "Tundra Ártica y Taiga Boreal",
        "bioma": "Taiga de abetos, permafrost y turba polar"
    },
    {
        "id": "monolitos",
        "name": "Valle Místico de los Monolitos",
        "bioma": "Menhires rúnicos, auroras boreales y fallas arcanas"
    },
    {
        "id": "estepa",
        "name": "Estepas de Vientolimpio",
        "bioma": "Pastizales ondulados, campamentos nómadas y viento continuo"
    },
    {
        "id": "canon",
        "name": "Cañón Rojo y Meseta Escarpada",
        "bioma": "Desfiladeros de arenisca roja y alfarería troglodita"
    },
    {
        "id": "ceniza",
        "name": "Tierras Yermas de Ceniza y Basalto",
        "bioma": "Campos de lava calcinada, fumarolas y azufre"
    },
    {
        "id": "delta",
        "name": "Manglares y Marisma del Delta Salino",
        "bioma": "Canales de marea, raíces aéreas y palafitos salobres"
    },
    {
        "id": "selva",
        "name": "Selva Tropical y Ruinas del Dosel",
        "bioma": "Vegetación ecuatorial espesa, cascadas y templos antiguos"
    }
]

# 160 Ubicaciones / Salas en los 20 Biomas
def get_all_locations() -> List[LocationSpace]:
    return [
        LocationSpace('plaza_valle', 'Plaza Mayor del Valle', 'valle', 'public', owner_npc=None, description='Centro social con fuente de piedra tallada y tablón comunal de anuncios y bandos.', capacity=35),
        LocationSpace('taberna_el_roble', 'Taberna El Roble', 'valle', 'commercial', owner_npc='Valia', description='Salón comunal con chimenea de piedra, olor a cerveza fresca, lumbre y mesas de roble macizo.', capacity=35),
        LocationSpace('posada_habitaciones', 'Habitaciones de Huéspedes de El Roble', 'valle', 'private', owner_npc='Valia', description='Ala residencial con alcobas privadas de posada para descansos y forasteros.', capacity=35),
        LocationSpace('templo_del_alba', 'Templo del Alba', 'valle', 'public', owner_npc='Elowen', description='Santuario silencioso de altos arcos ojivales, velas de cera virgen y banco de oración.', capacity=35),
        LocationSpace('celdas_templo', 'Claustro y Dormitorios del Templo', 'valle', 'private', owner_npc='Elowen', description='Celdas monásticas de piedra encalada donde descansan sacerdotisas y acólitos.', capacity=35),
        LocationSpace('tahona_mostrador', 'Tahona de Bruno (Mostrador)', 'valle', 'commercial', owner_npc='Bruno', description='Mostrador de pino donde se despachan hogazas crujientes de centeno y masa madre.', capacity=35),
        LocationSpace('tahona_obrador', 'Obrador y Horno de Leña de Bruno', 'valle', 'private', owner_npc='Bruno', description='Zona de trabajo con gran horno de piedra refractaria y artesas de amasado.', capacity=35),
        LocationSpace('casa_miller', 'Casa de la Familia Miller', 'valle', 'private', owner_npc='Bruno', description='Vivienda solariega de dos plantas compartida por el clan de panaderos Miller.', capacity=35),
        LocationSpace('academia_gramatica', 'Academia y Aula del Valle', 'valle', 'public', owner_npc='Aldous', description='Sala de estudio con pupitres de fresno, mapas astronómicos y tintero comunal.', capacity=35),
        LocationSpace('casa_profesores', 'Residencia de Maestros y Eruditos', 'valle', 'private', owner_npc='Aldous', description='Vivienda compartida repleta de anaqueles de pergaminos y encuadernaciones.', capacity=35),
        LocationSpace('taller_carpinteria_valle', 'Taller de Carpintería y Ebanistería', 'valle', 'commercial', owner_npc='Lucas', description='Banco de trabajo con garlopas, formones, escuadras y virutas aromáticas.', capacity=35),
        LocationSpace('herreria_valle', 'Fragua y Herrería del Valle', 'valle', 'commercial', owner_npc='Kaelen', description='Yunque resonante, fragua ardiente y herramientas agrícolas recién forjadas.', capacity=35),
        LocationSpace('casa_meretrices', 'Casa de las Meretrices (Salón de las Rosas)', 'valle', 'commercial', owner_npc='Madame Margot', description='Elegante caserón de dos plantas con cortinajes de terciopelo granate, alfombras de lana espesa, divanes de damasco y candelabros de latón. Espacio de veladas nocturnas, música de laúd, juegos de naipes y conversación galante.', capacity=35),
        LocationSpace('habitaciones_meretrices', 'Aposentos Privados de las Damas', 'valle', 'private', owner_npc='Madame Margot', description='Dormitorios íntimos y tocadores en la planta superior de la casa, perfumados con jazmín y agua de rosas.', capacity=35),
        LocationSpace('cantera_frente', 'Frente de Extracción Peña Gris', 'cantera', 'public', owner_npc='Garret', description='Corte vertical de granito donde resuenan mazas pesadas, cinceles y cuñas de hierro.', capacity=35),
        LocationSpace('mina_galeria_alta', 'Galería Minera Alta', 'cantera', 'commercial', owner_npc='Bran', description='Túnel apuntalado con recias vigas de roble de donde se extrae mena de hierro y cuarzo.', capacity=35),
        LocationSpace('mina_socavon_norte', 'Socavón de la Puerta Sellada', 'cantera', 'public', owner_npc=None, description='Antigua galería clausurada donde una misteriosa puerta de hierro con runas genera rumores.', capacity=35),
        LocationSpace('taller_picapedreros', 'Taller y Casetas de Cantería', 'cantera', 'commercial', owner_npc='Garret', description='Zona techada donde se escuadran sillares, pedestales y dinteles de piedra noble.', capacity=35),
        LocationSpace('casa_stonehammer', 'Casona Solariega Stonehammer', 'cantera', 'private', owner_npc='Garret', description='Residencia de muros de granito macizo del clan de canteros Stonehammer.', capacity=35),
        LocationSpace('barracones_mineros', 'Barracones Comunales de Peña Gris', 'cantera', 'private', owner_npc='Bran', description='Dormitorio colectivo con literas de pino y bancos para cuadrillas mineras.', capacity=35),
        LocationSpace('forja_cantera', 'Fragua de Mantenimiento de Cantera', 'cantera', 'commercial', owner_npc='Godric', description='Yunque y fragua dedicados a reparar picos, barrenas y cinceles de roca.', capacity=35),
        LocationSpace('forja_fundicion', 'Hornos de Fundición Peña Gris', 'cantera', 'commercial', owner_npc='Walter', description='Altos hornos que funden lingotes de hierro y bronce.', capacity=35),
        LocationSpace('casa_barrenistas', 'Pabellón de Barrenistas y Técnicos', 'cantera', 'private', owner_npc='Godric', description='Cuartos sobrios donde habitan los técnicos de excavación en roca dura.', capacity=35),
        LocationSpace('polvorin_cantera', 'Almacén Seguro de Herramientas', 'cantera', 'private', owner_npc='Garret', description='Depósito ventilado de piquetas, cuñas, palancas y poleas de carga.', capacity=35),
        LocationSpace('comedor_canteros', 'Cantina de los Picapedreros', 'cantera', 'commercial', owner_npc='Bran', description='Mesones corridos donde las cuadrillas almuerzan pucheros calientes.', capacity=35),
        LocationSpace('granja_campos', 'Campos de Cereal de las Tierras Altas', 'granja', 'commercial', owner_npc='Ronald', description='Extenso mar dorado de espigas de trigo y cebada mecidas por el viento de la meseta.', capacity=35),
        LocationSpace('molino_viento', 'Molino de Viento de las Alturas', 'granja', 'commercial', owner_npc='Tomas', description='Molino comunal de aspas encaladas y engranajes de madera de carpe.', capacity=35),
        LocationSpace('huertos_hortalizas', 'Huertos de Hortalizas y Raíces', 'granja', 'commercial', owner_npc='Nalia', description='Bancales fértiles de legumbres, puerros, coles, zanahorias y plantas aromáticas.', capacity=35),
        LocationSpace('establos_valle', 'Establos y Pastos Comunales', 'granja', 'commercial', owner_npc='Jarek', description='Cercados y cuadras limpias con pesebreras de avena y carretas agrícolas.', capacity=35),
        LocationSpace('establos_mulas', 'Establos y Picadero de Mulas', 'granja', 'commercial', owner_npc='Jarek', description='Cercados y cuadras limpias con pesebreras de avena y carretas agrícolas.', capacity=35),
        LocationSpace('pastos_altos_colina', 'Pastos Altos y Majada de Cabras', 'granja', 'public', owner_npc='Greta', description='Laderas herbosas donde pastan rebaños de cabras y ovejas de lana fina.', capacity=35),
        LocationSpace('casa_thorne', 'Caserío Solariego de los Thorne', 'granja', 'private', owner_npc='Ronald', description='Casa de campo de piedra y teja roja compartida por la familia Thorne.', capacity=35),
        LocationSpace('granero_comunal_altas', 'Granero y Silos Comunales', 'granja', 'private', owner_npc='Ronald', description='Silos de madera de pino elevados del suelo para proteger el cereal de la humedad.', capacity=35),
        LocationSpace('casa_pastores', 'Borda de los Pastores de Solsticio', 'granja', 'private', owner_npc='Greta', description='Cabaña de piedra rústica y techo de paja donde reposan los pastores.', capacity=35),
        LocationSpace('queseria_granja', 'Obrador Quesero de Greta', 'granja', 'commercial', owner_npc='Greta', description='Taller fresco con prensas de madera, cinchos de esparto y salmueras.', capacity=35),
        LocationSpace('lagar_tierras_altas', 'Lagar y Bodega de Sylvia', 'granja', 'commercial', owner_npc='Sylvia', description='Prensas de viga de roble y cubas de fermentación de vino de colina.', capacity=35),
        LocationSpace('bosque_aserradero', 'Aserradero Hidráulico de Sombraverde', 'bosque', 'commercial', owner_npc='Cedric', description='Sierras hidráulicas movidas por la fuerza del río que cortan tablones de roble.', capacity=35),
        LocationSpace('santuario_arbol_antiguo', 'Santuario del Tejo Milenario', 'bosque', 'public', owner_npc=None, description='Claro sagrado alrededor de un tejo de corteza rojiza y raíces titánicas.', capacity=35),
        LocationSpace('sendero_robles_viejos', 'Encrucijada de Senderos Forestales', 'bosque', 'public', owner_npc='Selene', description='Cruce de veredas señalizado con mojones de musgo que conduce al bosque profundo.', capacity=35),
        LocationSpace('cabana_ravenwood', 'Cabaña Refugio de los Ravenwood', 'bosque', 'private', owner_npc='Lorcan', description='Refugio de troncos de alerce integrado entre los árboles del clan Ravenwood.', capacity=35),
        LocationSpace('apiario_silvestre', 'Claro de las Colmenas y Miel', 'bosque', 'commercial', owner_npc='Rowan', description='Enjambres en troncos ahuecados rodeados de brezo, tomillo y flores silvestres.', capacity=35),
        LocationSpace('casa_apicultores', 'Cabaña de Rowan y los Apicultores', 'bosque', 'private', owner_npc='Rowan', description='Hogar rústico con aroma a cera virgen, miel de bosque y manojos de hierbas secas.', capacity=35),
        LocationSpace('observatorio_astral_bosque', 'Torre del Observatorio Astral', 'bosque', 'private', owner_npc='Yvaine', description='Torre de piedra en un altozano del bosque con astrolabios y prismas astronómicos.', capacity=35),
        LocationSpace('botica_bosque_hawthorne', 'Cabaña y Secadero Herbolario', 'bosque', 'commercial', owner_npc='Elena', description='Casa y taller botánico de las Hawthorne repleto de raíces curativas.', capacity=35),
        LocationSpace('casa_hawthorne', 'Hogar Familiar Hawthorne', 'bosque', 'private', owner_npc='Elena', description='Cabaña de madera con porche cuajado de tarros y ramilletes de salvia y lavanda.', capacity=35),
        LocationSpace('campamento_viveristas', 'Vivero Forestal de Plantones', 'bosque', 'public', owner_npc='Derek', description='Bancales de tierra negra donde crecen plantones de roble, tejo y haya para reforestación.', capacity=35),
        LocationSpace('lago_muelle', 'Muelle Fluvial del Lago Espejo', 'lago', 'public', owner_npc='Sira', description='Aguas mansas y transparentes donde atracan chalanas, botes y barcas de pesca.', capacity=35),
        LocationSpace('casa_lindqvist', 'Palafito Ribereño de los Lindqvist', 'lago', 'private', owner_npc='Sira', description='Vivienda elevada sobre pilotes de madera de fresno sobre la orilla del lago.', capacity=35),
        LocationSpace('cofradia_pescadores', 'Cofradía de Pescadores del Lago', 'lago', 'commercial', owner_npc='Mira', description='Edificio de piedra baja con lonja de truchas, básculas y almacén de sal.', capacity=35),
        LocationSpace('marisma_anguilas', 'Humedal Bajo y Puestos de Anguilas', 'lago', 'public', owner_npc='Fenn', description='Canales serpenteantes entre juncos y espadañas donde se fondean las nasas.', capacity=35),
        LocationSpace('humedales_bajos', 'Humedales y Juncales Fluviales', 'lago', 'public', owner_npc='Sira', description='Orillas pantanosas ricas en juncos, arcilla fresca y fauna acuática.', capacity=35),
        LocationSpace('refugio_pescador', 'Refugio de Sira sobre Pilotes', 'lago', 'private', owner_npc='Sira', description='Cabaña de madera sobre el agua con redes tendidas a secar.', capacity=35),
        LocationSpace('alberca_alquimica_lago', 'Alberca de Lirios de Fiona', 'lago', 'commercial', owner_npc='Fiona', description='Remanso de agua limpia donde se recolectan nenúfares y destilan esencias.', capacity=35),
        LocationSpace('alberca_lirios_fiona', 'Alberca y Destilería Floral', 'lago', 'commercial', owner_npc='Fiona', description='Remanso de agua limpia donde se recolectan nenúfares y destilan esencias.', capacity=35),
        LocationSpace('varadero_remeros', 'Varadero y Taller de Barquichuelos', 'lago', 'commercial', owner_npc='Torin', description='Rampa de madera para botar y calafatear esquifes y canoas fluviales.', capacity=35),
        LocationSpace('cabaña_rederos', 'Taller y Secadero de Redes', 'lago', 'commercial', owner_npc='Mira', description='Cobertizo techado de cañizo con ovillos de cáñamo, agujas de hueso y plomadas.', capacity=35),
        LocationSpace('refugio_anguileros', 'Choza de los Pescadores Nocturnos', 'lago', 'private', owner_npc='Fenn', description='Refugio abrigado de carrizos con faroles de aceite para guardias de noche.', capacity=35),
        LocationSpace('embarcadero_fluvial_norte', 'Embarcadero del Paso Fluvial', 'lago', 'public', owner_npc='Sira', description='Pantalán de tablas de alerce que sirve de cruce y vado entre las orillas.', capacity=35),
        LocationSpace('lavadero_comunal_lago', 'Lavadero y Pilones del Lago', 'lago', 'public', owner_npc=None, description='Pilones de granito con losas lisas donde los vecinos bajan a limpiar y conversar.', capacity=35),
        LocationSpace('plaza_mercaderes', 'Plaza del Gran Mercado Central', 'costa', 'public', owner_npc=None, description='Bazar bullicioso con toldos de lona, cambistas, joyeros, tenderos y marineros.', capacity=35),
        LocationSpace('lonja_puerto', 'Lonja de Pescado y Salazones', 'costa', 'commercial', owner_npc='Boris', description='Mercado con olor a salmuera, cajas de arenques frescos y regateo constante.', capacity=35),
        LocationSpace('almacenes_aduaneros', 'Almacenes Portuarios y Aduana Fiscal', 'costa', 'commercial', owner_npc='Julian', description='Grandes depósitos de fardos de ultramar custodiados por guardias de aduanas.', capacity=35),
        LocationSpace('astillero_ribera', 'Astillero Mayor de Goletas', 'costa', 'commercial', owner_npc='Torin', description='Cascos de buques en construcción sobre gradas de roble con calderos de brea.', capacity=35),
        LocationSpace('embarcadero_puerto', 'Muelle de Goletas y Bergantines', 'costa', 'public', owner_npc='Kendra', description='Pantalanes de piedra berroqueña donde fondean las embarcaciones de altura.', capacity=35),
        LocationSpace('mansion_beaumont', 'Mansión Señorial de los Beaumont', 'costa', 'private', owner_npc='Silas', description='Casona palaciega de piedra escuadrada y rejas de forja del clan banquero.', capacity=35),
        LocationSpace('casa_vane', 'Residencia Náutica de los Vane', 'costa', 'private', owner_npc='Kendra', description='Vivienda señorial con vistas a la bahía y despachos de capitanes de goleta.', capacity=35),
        LocationSpace('cuartel_guardia_puerto', 'Cuartel y Bastión de la Guardia', 'costa', 'private', owner_npc='Varek', description='Torreón defensivo con armería, sala de guardias y calabozo de guardia.', capacity=35),
        LocationSpace('taberna_ancla_vieja', 'Taberna El Ancla Oxidada', 'costa', 'commercial', owner_npc='Boris', description='Posada marinera con olor a ron, pescado frito y cánticos marineros.', capacity=35),
        LocationSpace('casa_navegantes', 'Albergue de Timoneles y Velámenes', 'costa', 'private', owner_npc='Beatrice', description='Caserón compartido por contramaestres, veleros y marineros de la dársena.', capacity=35),
        LocationSpace('casa_artesanos_puerto', 'Pabellón de Oficios y Telares', 'costa', 'private', owner_npc='Alida', description='Vivienda gremial donde descansan las tejedoras, tintoreras y modistas.', capacity=35),
        LocationSpace('atalaya_viento_frio', 'Atalaya del Viento Helado', 'montana', 'public', owner_npc='Alden', description='Torreón de vigía sobre riscos nevados con vistas al horizonte del valle.', capacity=35),
        LocationSpace('refugio_frostborn', 'Chalet Solariego de los Frostborn', 'montana', 'private', owner_npc='Bjorn', description='Recia edificación alpina de troncos gruesos y chimenea de piedra volcánica.', capacity=35),
        LocationSpace('paso_los_glaciares', 'Paso de los Glaciares y Grietas', 'montana', 'public', owner_npc='Freya', description='Senda escarpada tallada en el hielo y la roca viva con cuerdas de guía.', capacity=35),
        LocationSpace('caverna_eco_invernal', 'Cueva del Eco y Cristal de Nieve', 'montana', 'public', owner_npc='Bjorn', description='Caverna natural con estalactitas de hielo que refractan la luz de la ventisca.', capacity=35),
        LocationSpace('ermita_hielo_eterno', 'Ermita de Santa Bruma', 'montana', 'public', owner_npc='Lucas', description='Santuario de madera tallada en la cumbre para peregrinos y caminantes.', capacity=35),
        LocationSpace('taller_trineos_nieve', 'Taller de Trineos y Aperos de Hielo', 'montana', 'commercial', owner_npc='Bjorn', description='Obrador donde se fabrican esquís de fresno, trineos de carga y piolets.', capacity=35),
        LocationSpace('campamento_alpinistas', 'Refugio de Montañeros y Rescate', 'montana', 'private', owner_npc='Freya', description='Albergue de emergencia con leña seca, mantas de lana y reservas de tasajo.', capacity=35),
        LocationSpace('mina_cumbres', 'Socavón de las Cumbres Altas', 'montana', 'commercial', owner_npc='Bjorn', description='Excavación en el permafrost de donde se extraen vetas de hierro azul.', capacity=35),
        LocationSpace('casa_guardas_cumbres', 'Puesto de Vigías de la Cumbre', 'montana', 'private', owner_npc='Alden', description='Choza de piedra con muros dobles para resistir ventiscas árticas.', capacity=35),
        LocationSpace('mirador_del_aguila', 'Cresta del Águila Real', 'montana', 'public', owner_npc=None, description='Mirador panorámico sobre el abismo donde planean las grandes aves alpinas.', capacity=35),
        LocationSpace('cenaga_muelle_turba', 'Muelle de Turba de Aguasestancadas', 'pantano', 'public', owner_npc='Casilda', description='Pantalán rústico de estacas de aliso sobre aguas oscuras y flotantes.', capacity=35),
        LocationSpace('palafito_morla', 'Palafito Familiar de los Morla', 'pantano', 'private', owner_npc='Casilda', description='Vivienda de madera impregnada en brea levantada sobre aguas cenagosas.', capacity=35),
        LocationSpace('choza_unguentos_cienaga', 'Choza de Alquimia y Brebajes', 'pantano', 'commercial', owner_npc='Beltrán', description='Laboratorio rústico con retortas, alambiques y tarros de linimento y víboras.', capacity=35),
        LocationSpace('vado_fuegos_fatuos', 'Vado de los Fuegos Fatuos', 'pantano', 'public', owner_npc=None, description='Tremedal sombrío donde emergen luces azuladas de gas fosforescente entre la niebla.', capacity=35),
        LocationSpace('santuario_sauces_viejos', 'Santuario de los Sauces Hundidos', 'pantano', 'public', owner_npc='Beltrán', description='Claro acuático rodeado de ramas caídas y ofrendas a las aguas lentas.', capacity=35),
        LocationSpace('carbonera_pantano', 'Hornos de Carbón de Turba', 'pantano', 'commercial', owner_npc='Casilda', description='Pilas de combustión lenta que producen briquetas de combustible denso.', capacity=35),
        LocationSpace('cabaña_tramperos_pantano', 'Refugio de Cazadores de Marisma', 'pantano', 'private', owner_npc='Beltrán', description='Cabaña camuflada con juncos donde habitan los tramperos de nutrias.', capacity=35),
        LocationSpace('pozo_fango_negro', 'Extracción de Lodo Curativo', 'pantano', 'commercial', owner_npc='Casilda', description='Balsa de arcillas minerales y turbas sulfurosas para emplastos.', capacity=35),
        LocationSpace('puente_tablones_cienaga', 'Pasarela de Tablones Suspendidos', 'pantano', 'public', owner_npc=None, description='Largo camino de estacas y maderos que permite cruzar la marisma sin hundirse.', capacity=35),
        LocationSpace('casa_recolectores_marisma', 'Hospicio de los Recolectores', 'pantano', 'private', owner_npc='Casilda', description='Vivienda común sobre tierra firme con secaderos de líquenes y juncos.', capacity=35),
        LocationSpace('oasis_caravasar', 'Caravasar del Oasis Dorado', 'desierto', 'public', owner_npc='Samira', description='Patio de arcilla con arquerías, fuentes de agua fresca y descanso de caravanas.', capacity=35),
        LocationSpace('casa_alkhatib', 'Casa del Patio de los Al-Khatib', 'desierto', 'private', owner_npc='Tariq', description='Vivienda de adobes y cal con patio interior enlosado y alberca fresca.', capacity=35),
        LocationSpace('taller_vidrio_silice', 'Horno y Taller de Soplado de Vidrio', 'desierto', 'commercial', owner_npc='Tariq', description='Hornos de leña de taray a 1200 °C donde se soplan copas, frascos y vitrales.', capacity=35),
        LocationSpace('bazar_especias_dunas', 'Zoco de Especias y Tinturas', 'desierto', 'commercial', owner_npc='Samira', description='Puestos entoldados con canela, comino, azafrán, telas de seda y mirra.', capacity=35),
        LocationSpace('cenote_agua_sagrada', 'Cenote y Pozos Profundos', 'desierto', 'public', owner_npc='Zayd', description='Bóveda de piedra subterránea con estanque de agua dulce y fresca.', capacity=35),
        LocationSpace('pabellon_caravaneros', 'Albergue de Arrieros y Guías', 'desierto', 'private', owner_npc='Zayd', description='Salas con esteras de palma y alfombras para mercaderes y camelleros.', capacity=35),
        LocationSpace('taller_alfareria_dunas', 'Alfarería y Hornos de Tinajas', 'desierto', 'commercial', owner_npc='Tariq', description='Zona donde se moldean ánforas porosas que conservan el agua fría por evaporación.', capacity=35),
        LocationSpace('mirador_dunas_rojas', 'Mirador del Mar de Dunas', 'desierto', 'public', owner_npc='Samira', description='Cresta de arena roja que contempla los atardeceres dorados del desierto.', capacity=35),
        LocationSpace('casa_alfareros_oasis', 'Vivienda de Artesanos del Barro', 'desierto', 'private', owner_npc='Tariq', description='Caserón de adobe ventilado donde habitan modeladores y horneros de gres.', capacity=35),
        LocationSpace('cuadras_camelleros', 'Patios de Recuas y Monturas', 'desierto', 'commercial', owner_npc='Zayd', description='Cercados con abrevaderos para camellos, dromedarios y caballos del desierto.', capacity=35),
        LocationSpace('gran_fundicion_volcan', 'Gran Fundición de Altos Hornos', 'volcan', 'commercial', owner_npc='Walter', description='Batería de hornos de cuba alimentados con mineral de hierro, carbón y caliza.', capacity=35),
        LocationSpace('forja_acero_pesado', 'Fragua y Herrería Pesada', 'volcan', 'commercial', owner_npc='Kaelen', description='Pesados martillos de caída accionados por engranajes para forjar lingotes y rejas.', capacity=35),
        LocationSpace('casa_sterling', 'Casona Solariega de los Sterling', 'volcan', 'private', owner_npc='Kaelen', description='Vivienda de muros de basalto negro y rejas de acero del clan forjador.', capacity=35),
        LocationSpace('casa_calderon', 'Vivienda de los Calderón', 'volcan', 'private', owner_npc='Ignacio', description='Casa de piedra volcánica compartida por los artesanos de calderería.', capacity=35),
        LocationSpace('boca_volcan_obsidiana', 'Boca de la Caldera y Lava Mansa', 'volcan', 'public', owner_npc='Ignacio', description='Mirador sobre el lago de roca fundida de donde se extrae obsidiana negra.', capacity=35),
        LocationSpace('termas_azufre_caldera', 'Termas Minero-Medicinales', 'volcan', 'public', owner_npc='Maeve', description='Piscinas naturales de agua caliente sulfurosa para alivio de fatigas musculares.', capacity=35),
        LocationSpace('termas_azufre_natural', 'Termas de Azufre Natural', 'volcan', 'public', owner_npc='Maeve', description='Piscinas naturales de agua caliente sulfurosa para alivio de fatigas musculares.', capacity=35),
        LocationSpace('taller_armero_volcan', 'Taller de Escudos y Corazas', 'volcan', 'commercial', owner_npc='Walter', description='Espacio especializado en temple al aceite de corazas, cotas y rodelas.', capacity=35),
        LocationSpace('barracones_fundidores', 'Aposentos de Cuadrillas de Forja', 'volcan', 'private', owner_npc='Kaelen', description='Alojamiento resistente al calor con camas de cuero y ventilación cruzada.', capacity=35),
        LocationSpace('polvorin_azufre', 'Almacén de Carbón y Pirotecnia', 'volcan', 'private', owner_npc='Ignacio', description='Depósito excavado en la toba volcánica para resguardar materiales combustibles.', capacity=35),
        LocationSpace('mirador_las_cenizas', 'Risco de las Columnas de Humo', 'volcan', 'public', owner_npc=None, description='Balcón de basalto que domina el valle ardiente y las fumarolas de azufre.', capacity=35),
        LocationSpace('bosque_esporas_luminosas', 'Bosque de Esporas Bioluminiscentes', 'subterraneo', 'public', owner_npc='Bran', description='Gruta colosal donde hongos gigantes emiten una fosforescencia esmeralda y violeta.', capacity=35),
        LocationSpace('camara_geodas_cuarzo', 'Cripta de Cuarzos Gigantes', 'subterraneo', 'commercial', owner_npc='Thalia', description='Cavidad recubierta de prismas de cuarzo transparente de varios metros de altura.', capacity=35),
        LocationSpace('dintel_ciclopeo_abismo', 'Dintel Ciclópeo del Misterio', 'subterraneo', 'public', owner_npc='Garret', description='Arco monumental de piedra milenaria labrada con signos desconocidos.', capacity=35),
        LocationSpace('refugio_minero_profundo', 'Pabellón de Mineros de Profundidad', 'subterraneo', 'private', owner_npc='Bran', description='Refugio apuntalado con recias maderas donde habitan los picadores abisales.', capacity=35),
        LocationSpace('rio_sin_sol_embarcadero', 'Embarcadero del Río Subterráneo', 'subterraneo', 'commercial', owner_npc='Dorian', description='Aguas negras subterráneas navegadas por barcas de fondo plano.', capacity=35),
        LocationSpace('criptas_del_silencio', 'Criptas del Archivo Olvidado', 'subterraneo', 'private', owner_npc='Dorian', description='Bóvedas excavadas donde se conservan códices y testamentos en piedra.', capacity=35),
        LocationSpace('taller_lapidarios_abismo', 'Taller de Pulido de Gemas Abisales', 'subterraneo', 'commercial', owner_npc='Thalia', description='Muelas de diamante y esmeril donde se facetizan gemas de la oscuridad.', capacity=35),
        LocationSpace('casa_lapidarios', 'Aposentos de los Joyeros Abisales', 'subterraneo', 'private', owner_npc='Thalia', description='Vivienda cálida excavada en la arenisca con lámparas de aceite de linaza.', capacity=35),
        LocationSpace('caverna_los_ecos', 'Cámara Acústica de las Campanas', 'subterraneo', 'public', owner_npc=None, description='Gran domo de piedra donde cualquier susurro se amplifica con resonancias armónicas.', capacity=35),
        LocationSpace('gruta_las_aguas_vivas', 'Manantial Subterráneo Puro', 'subterraneo', 'public', owner_npc='Bran', description='Fuente cristalina de agua mineral fría que brota de la roca viva.', capacity=35),
        LocationSpace('torre_faro_coral', 'Torre del Faro de Coral', 'isla', 'public', owner_npc='Roderick', description='Faro de sillería sobre los arrecifes cuya linterna de aceite guía a las naves.', capacity=35),
        LocationSpace('cala_marea_roderick', 'Cala Protegida del Arrecife', 'isla', 'commercial', owner_npc='Roderick', description='Pequeña rada abrigada por barreras de coral turquesa para barcazas.', capacity=35),
        LocationSpace('cala_contrabandistas', 'Cala de los Contrabandistas', 'isla', 'commercial', owner_npc='Roderick', description='Cala resguardada entre escollos donde atracan barcos discretos.', capacity=35),
        LocationSpace('arrecife_conchas_mira', 'Playa de Conchas y Nácar', 'isla', 'public', owner_npc='Mira', description='Orilla arenosa blanca cuajada de conchas marinas, estrellas y perlas.', capacity=35),
        LocationSpace('casa_isabel_alfarera', 'Taller y Casa Alfarera de Isabel', 'isla', 'private', owner_npc='Isabel', description='Casa con patio frente al mar con hornos de alfarería y tornos de madera.', capacity=35),
        LocationSpace('nave_velamenes_beatrice', 'Nave de Costura de Velámenes', 'isla', 'commercial', owner_npc='Beatrice', description='Gran cobertizo de madera donde se cosen lonas, velas de goleta y toldos.', capacity=35),
        LocationSpace('casa_guy', 'Residencia Marina de Guy', 'isla', 'private', owner_npc='Guy', description='Cabaña luminosa con terraza sobre el mar azul donde Guy reflexiona y conversa.', capacity=35),
        LocationSpace('albergue_pescadores_isla', 'Caserón de los Buzos y Pescadores', 'isla', 'private', owner_npc='Roderick', description='Hospicio comunal donde descansan los buzos de perlas y pescadores de arrecife.', capacity=35),
        LocationSpace('taller_zapatero_callum', 'Taller Guarnicionero de Callum', 'isla', 'commercial', owner_npc='Callum', description='Puesto de curtido y cosido de botas de cuero marino impermeables.', capacity=35),
        LocationSpace('casa_artesanos_isla', 'Pabellón de los Tejedores de Vela', 'isla', 'private', owner_npc='Beatrice', description='Vivienda compartida por las costureras y aprendices de velamen.', capacity=35),
        LocationSpace('varadero_isleno', 'Varadero y Tinglado de Boyas', 'isla', 'public', owner_npc='Roderick', description='Rampa de madera con boyas de corcho, anclas y cabos de amarre.', capacity=35),
        LocationSpace('mirador_los_horizontes', 'Cresta del Fin del Mundo', 'isla', 'public', owner_npc='Guy', description='Punta rocosa donde rompen las olas atlánticas y se contempla la inmensidad del océano.', capacity=35),
        LocationSpace('puerto_fiordos', 'Dársena de Drakkars de Viento Ártico', 'fiordos', 'commercial', owner_npc='Virgilio', description='Muelle de madera de pino negro donde atracan barcos balleneros y lanchas de pesca en hielo.', capacity=40),
        LocationSpace('casa_fiordos_norse', 'Chalet de Pieles y Madera de los Frostborn Norte', 'fiordos', 'private', owner_npc='Torvaldo', description='Refugio sólido de troncos ensamblados con chimenea de turba y pieles de foca.', capacity=20),
        LocationSpace('acantilado_fiordo', 'Mirador del Vado de las Ballenas', 'fiordos', 'public', owner_npc=None, description='Risco escarpado con vistas imponentes a las aguas heladas y los icebergs flotantes.', capacity=35),
        LocationSpace('cueva_hielo_fiordos', 'Santuario Subglacial de las Mareas', 'fiordos', 'public', owner_npc=None, description='Caverna natural esculpida por el agua marina bajo la masa del glaciar, con reflejos azulados.', capacity=30),
        LocationSpace('campamento_taiga', 'Refugio de Tramperos de la Taiga Boreal', 'tundra', 'commercial', owner_npc='Nemesio', description='Puesto avanzado de leñadores y cazadores de pieles con lumbre comunal y cecina colgada.', capacity=40),
        LocationSpace('casa_tundra_hermits', 'Cabaña Aislada de los Guías del Hielo', 'tundra', 'private', owner_npc='Saturnina', description='Refugio semienterrado en la nieve para resguardarse del viento blanco y las ventiscas.', capacity=20),
        LocationSpace('bosque_abetos_helados', 'Espesura de Abetos Escarchados', 'tundra', 'public', owner_npc=None, description='Bosque cerrado de coníferas cubiertas de agujas de hielo donde reina un silencio sepulcral.', capacity=35),
        LocationSpace('circulo_piedras_tundra', 'Túmulo Glaciar de los Antiguos', 'tundra', 'public', owner_npc=None, description='Monumento de lajas de pizarra cubiertas de líquenes polares y ofrendas de cuernos de alce.', capacity=25),
        LocationSpace('santuario_monolitos', 'Círculo Arcano de Menhires y Runas', 'monolitos', 'public', owner_npc='Apolonia', description='Anillo sagrado de gigantescos monolitos de granito negro grabados con inscripciones rúnicas luminosas.', capacity=50),
        LocationSpace('observatorio_auroras', 'Torre de Cristal y Observatorio Astral', 'monolitos', 'commercial', owner_npc='Severo', description='Torre cilíndrica con telescopios de bronce y lentes de cuarzo para estudiar las auroras boreales.', capacity=30),
        LocationSpace('casa_eremitas_runas', 'Morada de los Custodios de la Piedra', 'monolitos', 'private', owner_npc='Apolonia', description='Vivienda austera labrada en el corazón de una roca milenaria con pergaminos de astronomía.', capacity=20),
        LocationSpace('grieta_energia_telurica', 'Falla Luminosa de Cuarzo Rúnico', 'monolitos', 'public', owner_npc=None, description='Hondonada en la roca viva de donde brota un resplandor violeta y calor geotérmico suave.', capacity=35),
        LocationSpace('campamento_nomada_yurtas', 'Poblado de Yurtas de Vientolimpio', 'estepa', 'public', owner_npc='Batu', description='Campamento circular de tiendas de fieltro blanco con humo oloroso a tomillo y grasa de caballo.', capacity=50),
        LocationSpace('casa_pastores_estepa', 'Yurta Mayor de los Criadores de Caballos', 'estepa', 'private', owner_npc='Batu', description='Amplia yurta decorada con tapices bordados, arneses de plata y alfombras de lana pura.', capacity=25),
        LocationSpace('picadero_caballos_estepa', 'Cercado y Cuadra de Sementales Esteparios', 'estepa', 'commercial', owner_npc='Altan', description='Pistas de doma y establos al aire libre donde se crían veloces corceles de estepa.', capacity=45),
        LocationSpace('colina_del_viento_eterno', 'Túmulo de los Estandartes del Viento', 'estepa', 'public', owner_npc=None, description='Colina despejada coronada por mástiles con cintas votivas que ondean bajo el vendaval constante.', capacity=30),
        LocationSpace('poblado_meseta_roja', 'Pueblo Colgado del Cañón Rojo', 'canon', 'public', owner_npc='Joaquín', description='Casas escalonadas talladas en el acantilado de piedra arenisca roja comunicadas por pasarelas.', capacity=45),
        LocationSpace('casa_canteros_arcilla', 'Vivienda Troglodita de Arcilla Escarlata', 'canon', 'private', owner_npc='Joaquín', description='Morada fresca excavada en la pared del cañón protegida del sol del mediodía.', capacity=20),
        LocationSpace('puente_colgante_abismo', 'Paso del Puente de Cuerdas de la Garganta', 'canon', 'public', owner_npc=None, description='Vertiginoso puente colgante de tablones de cedro y maromas sobre un abismo de cien metros.', capacity=25),
        LocationSpace('taller_alfareria_roja', 'Hornos y Alfarería de Terracota del Cañón', 'canon', 'commercial', owner_npc='Trinidad', description='Torno artesanal y hornos de leña donde se cuecen cántaros y tejas de barro rojo.', capacity=35),
        LocationSpace('fortaleza_basalto_ceniza', 'Fortín de Piedra Negra y Carbonera', 'ceniza', 'commercial', owner_npc='Secundino', description='Baluarte de sillares de basalto oscuro donde se almacena carbón mineral y cal viva.', capacity=40),
        LocationSpace('casa_recolectores_ceniza', 'Búnker de Basalto de los Buscadores de Escoria', 'ceniza', 'private', owner_npc='Tiburcio de Mineros', description='Refugio hermético con dobles postigos para evitar que la ceniza volcánica penetre en la alcoba.', capacity=20),
        LocationSpace('campo_fumarolas_azufre', 'Yacimiento de Azufre y Vapor Piroclástico', 'ceniza', 'public', owner_npc=None, description='Planicie calcinada salpicada de respiraderos de vapor ardiente y costras amarillas de mineral.', capacity=30),
        LocationSpace('aldea_palafitos_delta', 'Muelle Comunal de los Pescadores de Marea', 'delta', 'public', owner_npc='Nicanor', description='Pasarelas de madera sobre pilotes entre raíces de manglar donde se amarran canoas de fondo plano.', capacity=45),
        LocationSpace('casa_delta_salino', 'Palafito de Junco y Madera de Marisma', 'delta', 'private', owner_npc='Nicanor', description='Vivienda ligera elevada sobre el agua con techumbre de hojas de palma y redes colgadas.', capacity=20),
        LocationSpace('pesqueria_marisco_delta', 'Lonja de Cangrejos y Ahumadero Salino', 'delta', 'commercial', owner_npc='Práxedes', description='Secaderos de salazón, nasas de mimbre para centollas y ahumaderos de pescado de estero.', capacity=35),
        LocationSpace('campamento_arqueologia_selva', 'Avanzada de Exploradores del Dosel', 'selva', 'commercial', owner_npc='Leopoldo de Selva', description='Toldos impermeables, mesas de dibujo cartográfico y cajas de muestras botánicas protegidas de la humedad.', capacity=40),
        LocationSpace('casa_dosel_arboreo', 'Cabaña en las Ramas del Gran Árbol Sagrado', 'selva', 'private', owner_npc='Leopoldo de Selva', description='Estructura colgante a treinta metros del suelo comunicada por poleas y puentes de lianas.', capacity=20),
        LocationSpace('ruinas_templo_antiguo', 'Templo de Piedra Verde y Lianas Milenarias', 'selva', 'public', owner_npc=None, description='Muros ciclópeos devorados por la vegetación tropical con bajorrelieves de divinidades olvidadas.', capacity=45),
    ]

# Población de 200 NPCs Orgánicos con Casas y Lugares de Trabajo
def get_all_npcs() -> List[Dict[str, Any]]:
    return [
    {
        "name": "Bruno",
        "family": "Familia Miller",
        "age": 56,
        "gender": "Masculino",
        "role": "Maestro Panadero",
        "residence_id": "casa_miller",
        "workplace_id": "tahona_mostrador",
        "current_location": "tahona_mostrador",
        "hobby": "Botánica silvestre y recolección de aromáticas",
        "pad": {
            "pleasure": 0.35,
            "arousal": 0.4,
            "dominance": 0.5
        },
        "values": [
            "Paciencia artesanal",
            "Alimento honesto",
            "Protección vecinal"
        ],
        "dialogue_tone": "Paternal, severo con el trabajo, habla con metáforas de masa y leña.",
        "existential_longing": "Transmitir su levadura madre centenaria a su hijo antes de que las prisas comerciales destruyan el oficio.",
        "shift_type": "diurnal"
    },
    {
        "name": "Hal",
        "family": "Familia Miller",
        "age": 19,
        "gender": "Masculino",
        "role": "Aprendiz de Tahona y Hornero",
        "residence_id": "casa_miller",
        "workplace_id": "tahona_obrador",
        "current_location": "tahona_obrador",
        "hobby": "Cálculo mental de tiempos de fermentación",
        "pad": {
            "pleasure": 0.2,
            "arousal": 0.6,
            "dominance": -0.2
        },
        "values": [
            "Diligencia",
            "Aprender de su padre",
            "Puntualidad en el alba"
        ],
        "dialogue_tone": "Respetuoso, despierto, manos siempre enharinadas y mirada atenta al tiro del horno.",
        "existential_longing": "Demostrar a su padre Bruno que puede hornear una masa sin quemar la corteza ni apelmazar la miga.",
        "shift_type": "diurnal"
    },
    {
        "name": "Ronald",
        "family": "Familia Thorne",
        "age": 62,
        "gender": "Masculino",
        "role": "Agricultor Patriarca",
        "residence_id": "casa_thorne",
        "workplace_id": "granja_campos",
        "current_location": "granja_campos",
        "hobby": "Talla de bastones de fresno y meteorología popular",
        "pad": {
            "pleasure": 0.1,
            "arousal": 0.2,
            "dominance": 0.3
        },
        "values": [
            "Respeto a las estaciones",
            "Esfuerzo físico",
            "Previsión ante sequías"
        ],
        "dialogue_tone": "Pausado, voz terrosa y profunda, curtida por cuarenta inviernos en la meseta.",
        "existential_longing": "Ver a su hija Nalia y su yerno Jarek asegurar las cosechas del valle ante los años secos que se avecinan.",
        "shift_type": "diurnal"
    },
    {
        "name": "Nalia",
        "family": "Familia Thorne",
        "age": 31,
        "gender": "Femenino",
        "role": "Hortelana de Legumbres y Raíces",
        "residence_id": "casa_thorne",
        "workplace_id": "huertos_hortalizas",
        "current_location": "huertos_hortalizas",
        "hobby": "Injertos de árboles frutales y conservación de semillas",
        "pad": {
            "pleasure": 0.3,
            "arousal": 0.3,
            "dominance": 0.4
        },
        "values": [
            "Tierra viva",
            "Alimento sano",
            "Generosidad comunitaria"
        ],
        "dialogue_tone": "Práctica, risueña, delantal lleno de brotes verdes y olor a tierra húmeda.",
        "existential_longing": "Lograr una variedad de trigo y legumbre resistente a las heladas de montaña.",
        "shift_type": "diurnal"
    },
    {
        "name": "Jarek",
        "family": "Familia Thorne",
        "age": 39,
        "gender": "Masculino",
        "role": "Carretero y Criador de Mulas",
        "residence_id": "casa_thorne",
        "workplace_id": "establos_valle",
        "current_location": "establos_valle",
        "hobby": "Engrase de ruedas y guarnición de arneses",
        "pad": {
            "pleasure": 0.2,
            "arousal": 0.4,
            "dominance": 0.5
        },
        "values": [
            "Bestias bien comidas",
            "Cargas seguras",
            "Caminos transitables"
        ],
        "dialogue_tone": "Voz ronca acostumbrada a arrear tiros de mulas, fusta de cuero al cinto.",
        "existential_longing": "Mantener abiertas las rutas de transporte entre el valle y la costa frente a los asaltantes.",
        "shift_type": "diurnal"
    },
    {
        "name": "Sira",
        "family": "Familia Lindqvist",
        "age": 24,
        "gender": "Femenino",
        "role": "Pescadora Fluvial y Rastreadora",
        "residence_id": "casa_lindqvist",
        "workplace_id": "lago_muelle",
        "current_location": "lago_muelle",
        "hobby": "Natación en aguas heladas y observación de nutrias",
        "pad": {
            "pleasure": 0.4,
            "arousal": 0.45,
            "dominance": 0.55
        },
        "values": [
            "Libertad ribereña",
            "Conocimiento del cauce",
            "Autosuficiencia"
        ],
        "dialogue_tone": "Ágil, habla con metáforas de corrientes y remolinos, mirada penetrante.",
        "existential_longing": "Descubrir el origen del río subterráneo que mana bajo la caverna abisal.",
        "shift_type": "diurnal"
    },
    {
        "name": "Mira",
        "family": "Familia Lindqvist",
        "age": 38,
        "gender": "Femenino",
        "role": "Pescadora de Bajura y Redera",
        "residence_id": "casa_lindqvist",
        "workplace_id": "refugio_pescador",
        "current_location": "refugio_pescador",
        "hobby": "Reparación de mallas náuticas y cantos de bogas",
        "pad": {
            "pleasure": 0.2,
            "arousal": 0.4,
            "dominance": 0.45
        },
        "values": [
            "Red limpia",
            "Pesca justa",
            "Protección de los alevines"
        ],
        "dialogue_tone": "Curada por el sol y la salitre, manos encallecidas y voz firme de patrona.",
        "existential_longing": "Que las aguas del lago permanezcan limpias del vertido de las fundiciones del volcán.",
        "shift_type": "diurnal"
    },
    {
        "name": "Fenn",
        "family": "Familia Lindqvist",
        "age": 29,
        "gender": "Masculino",
        "role": "Pescador Nocturno de Anguilas",
        "residence_id": "casa_lindqvist",
        "workplace_id": "humedales_bajos",
        "current_location": "humedales_bajos",
        "hobby": "Observación de aves zancudas en los juncales",
        "pad": {
            "pleasure": 0.15,
            "arousal": 0.3,
            "dominance": 0.3
        },
        "values": [
            "Sigilo en la niebla",
            "Paciencia en la noche",
            "Respeto a las sombras"
        ],
        "dialogue_tone": "Habla en susurros pausados para no ahuyentar la pesca en la marisma.",
        "existential_longing": "Encontrar la legendaria anguila plateada de los mitos fundadores del río.",
        "shift_type": "nocturnal"
    },
    {
        "name": "Garret",
        "family": "Familia Stonehammer",
        "age": 41,
        "gender": "Masculino",
        "role": "Picapedrero / Cantero Mayor",
        "residence_id": "casa_stonehammer",
        "workplace_id": "cantera_frente",
        "current_location": "cantera_frente",
        "hobby": "Talla de pequeñas figurillas de piedra noble",
        "pad": {
            "pleasure": 0.1,
            "arousal": 0.5,
            "dominance": 0.65
        },
        "values": [
            "Fuerza honrada",
            "Lealtad de cuadrilla",
            "Desprecio al charlatán"
        ],
        "dialogue_tone": "Directo, parco en palabras, voz grave que retumba como un golpe de maza.",
        "existential_longing": "Descifrar el misterio de la puerta rúnica sellada en el socavón norte de la mina.",
        "shift_type": "diurnal"
    },
    {
        "name": "Orson",
        "family": "Familia Stonehammer",
        "age": 46,
        "gender": "Masculino",
        "role": "Albañil y Maestro de Mortero",
        "residence_id": "casa_stonehammer",
        "workplace_id": "taller_picapedreros",
        "current_location": "taller_picapedreros",
        "hobby": "Geometría de arcos ojivales y bóvedas de crucería",
        "pad": {
            "pleasure": 0.25,
            "arousal": 0.35,
            "dominance": 0.5
        },
        "values": [
            "Plomada recta",
            "Cal bien apagada",
            "Muros que resistan siglos"
        ],
        "dialogue_tone": "Prudente, mide todo con vara de boj, habla con precisión geométrica.",
        "existential_longing": "Levantar un acueducto que lleve agua desde las cumbres heladas hasta las dunas de terracota.",
        "shift_type": "diurnal"
    },
    {
        "name": "Godric",
        "family": "Familia Stonehammer",
        "age": 49,
        "gender": "Masculino",
        "role": "Entibador y Barrenista",
        "residence_id": "casa_stonehammer",
        "workplace_id": "barracones_mineros",
        "current_location": "barracones_mineros",
        "hobby": "Cálculo de cargas de sustentación de galerías",
        "pad": {
            "pleasure": 0.15,
            "arousal": 0.45,
            "dominance": 0.55
        },
        "values": [
            "Viga de roble maciza",
            "Apuntalamiento sólido",
            "Cero derrumbes"
        ],
        "dialogue_tone": "Técnico y tosco, golpea los maderos con el nudillo antes de pronunciarse.",
        "existential_longing": "Garantizar que ningún minero quede atrapado bajo tierra en Peña Gris.",
        "shift_type": "diurnal"
    },
    {
        "name": "Julian",
        "family": "Familia Beaumont",
        "age": 45,
        "gender": "Masculino",
        "role": "Tasador y Gerente de Aduanas",
        "residence_id": "mansion_beaumont",
        "workplace_id": "almacenes_aduaneros",
        "current_location": "almacenes_aduaneros",
        "hobby": "Colección de monedas raras y balances de fletes de ultramar",
        "pad": {
            "pleasure": 0.1,
            "arousal": 0.35,
            "dominance": 0.8
        },
        "values": [
            "Control burocrático",
            "Maximización de aranceles",
            "Orden institucional"
        ],
        "dialogue_tone": "Autoritario, pulcro, ajusta sus quevedos dorados con desdén hacia la informalidad.",
        "existential_longing": "Monopolizar los almacenes de depósito de toda la costa de Bahiagris.",
        "shift_type": "diurnal"
    },
    {
        "name": "Silas",
        "family": "Familia Beaumont",
        "age": 52,
        "gender": "Masculino",
        "role": "Banquero y Prestamista Mayor",
        "residence_id": "mansion_beaumont",
        "workplace_id": "almacenes_aduaneros",
        "current_location": "almacenes_aduaneros",
        "hobby": "Ajedrez por correspondencia y contratos de interés compuesto",
        "pad": {
            "pleasure": 0.15,
            "arousal": 0.4,
            "dominance": 0.7
        },
        "values": [
            "Solvencia garantizada",
            "Riesgo calculado",
            "Cumplimiento de pagarés"
        ],
        "dialogue_tone": "Cortés pero gélido, siempre calculando los márgenes de ganancia con su pluma.",
        "existential_longing": "Establecer la moneda 'FreeBuck' como patrón monetario universal e ineludible.",
        "shift_type": "diurnal"
    },
    {
        "name": "Dorian",
        "family": "Familia Beaumont",
        "age": 33,
        "gender": "Masculino",
        "role": "Escribano y Notario Mayor",
        "residence_id": "mansion_beaumont",
        "workplace_id": "plaza_mercaderes",
        "current_location": "plaza_mercaderes",
        "hobby": "Caligrafía gótica y estudio de ordenanzas antiguas",
        "pad": {
            "pleasure": 0.25,
            "arousal": 0.25,
            "dominance": 0.4
        },
        "values": [
            "Fidelidad a la letra",
            "Sello de cera legal",
            "Imparcialidad notarial"
        ],
        "dialogue_tone": "Metódico, dedos manchados de tinta de agallas, habla en términos de actas y cláusulas.",
        "existential_longing": "Redactar el código civil que armonice las leyes de los gremios del valle con la corona.",
        "shift_type": "diurnal"
    },
    {
        "name": "Kaelen",
        "family": "Familia Sterling",
        "age": 39,
        "gender": "Masculino",
        "role": "Herrero Forjador de Herramientas",
        "residence_id": "casa_sterling",
        "workplace_id": "herreria_valle",
        "current_location": "herreria_valle",
        "hobby": "Lucha de brazos en tabernas y canto coral de fragua",
        "pad": {
            "pleasure": 0.3,
            "arousal": 0.6,
            "dominance": 0.7
        },
        "values": [
            "Temple de acero",
            "Precio justo al campesino",
            "Hierro sin escoria"
        ],
        "dialogue_tone": "Brazos como troncos, risotadas estruendosas entre martillazos sobre el yunque.",
        "existential_longing": "Forjar un arado de acero templado que no se melle jamás contra el pedregal.",
        "shift_type": "diurnal"
    },
    {
        "name": "Walter",
        "family": "Familia Sterling",
        "age": 53,
        "gender": "Masculino",
        "role": "Fundidor y Maestro de Crisol",
        "residence_id": "casa_sterling",
        "workplace_id": "forja_fundicion",
        "current_location": "forja_fundicion",
        "hobby": "Fundición artística de campanas de bronce con grabados",
        "pad": {
            "pleasure": 0.2,
            "arousal": 0.5,
            "dominance": 0.55
        },
        "values": [
            "Calor constante",
            "Fluidez del colado",
            "Aleación perfecta"
        ],
        "dialogue_tone": "Delantal de cuero ennegrecido, habla midiendo el color de la brasa con la mirada.",
        "existential_longing": "Fundir la gran campana del alba que se escuche desde el volcán hasta la costa.",
        "shift_type": "diurnal"
    },
    {
        "name": "Callum",
        "family": "Familia Sterling",
        "age": 38,
        "gender": "Masculino",
        "role": "Guarnicionero y Zapatero de Cuero",
        "residence_id": "casa_sterling",
        "workplace_id": "taller_zapatero_callum",
        "current_location": "taller_zapatero_callum",
        "hobby": "Grabado a fuego en cuero de vaca y curtido natural",
        "pad": {
            "pleasure": 0.25,
            "arousal": 0.3,
            "dominance": 0.45
        },
        "values": [
            "Costura doble encerada",
            "Cuero impermeable",
            "Calzado que proteja el pie"
        ],
        "dialogue_tone": "Voz templada, rodeado de leznas, martillos de zapatero y olor a tanino.",
        "existential_longing": "Diseñar unas botas de marcha que aíslen el frío extremo de los glaciares de Vientofrío.",
        "shift_type": "diurnal"
    },
    {
        "name": "Elena",
        "family": "Familia Hawthorne",
        "age": 28,
        "gender": "Femenino",
        "role": "Boticaria / Herbolaria Mayor",
        "residence_id": "casa_hawthorne",
        "workplace_id": "casa_hawthorne",
        "current_location": "casa_hawthorne",
        "hobby": "Lectura de crónicas botánicas y alquimia experimental",
        "pad": {
            "pleasure": 0.2,
            "arousal": 0.3,
            "dominance": 0.4
        },
        "values": [
            "Rigor empírico",
            "Salud comunitaria",
            "Verdad comprobada"
        ],
        "dialogue_tone": "Analítica, aguda, escéptica ante supersticiones pero compasiva en el dolor.",
        "existential_longing": "Descubrir la cura definitiva para las fiebres de pantano que debilitan a los leñadores.",
        "shift_type": "diurnal"
    },
    {
        "name": "Fiona",
        "family": "Familia Hawthorne",
        "age": 34,
        "gender": "Femenino",
        "role": "Destiladora de Esencias y Óleos",
        "residence_id": "casa_hawthorne",
        "workplace_id": "alberca_alquimica_lago",
        "current_location": "alberca_alquimica_lago",
        "hobby": "Acuarela natural con tintes de flores silvestres",
        "pad": {
            "pleasure": 0.35,
            "arousal": 0.25,
            "dominance": 0.35
        },
        "values": [
            "Aromas puros",
            "Destilación paciente",
            "Alivio del espíritu"
        ],
        "dialogue_tone": "Voz suave y tranquilizadora, manos oliendo siempre a romero y azahar.",
        "existential_longing": "Destilar una esencia calmante que apague las pesadillas de los veteranos de guerra.",
        "shift_type": "diurnal"
    },
    {
        "name": "Maeve",
        "family": "Familia Hawthorne",
        "age": 59,
        "gender": "Femenino",
        "role": "Curandera de Huesos y Vendajes",
        "residence_id": "casa_hawthorne",
        "workplace_id": "termas_azufre_natural",
        "current_location": "termas_azufre_natural",
        "hobby": "Compota de manzanas y ungüentos de árnica",
        "pad": {
            "pleasure": 0.3,
            "arousal": 0.4,
            "dominance": 0.6
        },
        "values": [
            "Hueso en su sitio",
            "Firmeza en la cura",
            "Alivio del sufrimiento"
        ],
        "dialogue_tone": "Severa pero maternal, no tolera que los pacientes se quejen por un vendaje apretado.",
        "existential_longing": "Legar a sus hijas Elena y Fiona todo el saber anatómico tradicional antes de retirarse.",
        "shift_type": "diurnal"
    },
    {
        "name": "Kendra",
        "family": "Familia Vane",
        "age": 36,
        "gender": "Femenino",
        "role": "Patrona de Goleta Costera",
        "residence_id": "casa_vane",
        "workplace_id": "embarcadero_puerto",
        "current_location": "embarcadero_puerto",
        "hobby": "Navegación astronómica con sextante de latón",
        "pad": {
            "pleasure": 0.4,
            "arousal": 0.55,
            "dominance": 0.7
        },
        "values": [
            "Mando firme en cubierta",
            "Casco estanco",
            "Ningún marinero atrás"
        ],
        "dialogue_tone": "Voz de mando clara que se sobrepone al viento del puerto y al oleaje.",
        "existential_longing": "Trazar una carta náutica segura que atraviese los escollos del archipiélago de coral.",
        "shift_type": "diurnal"
    },
    {
        "name": "Roderick",
        "family": "Familia Vane",
        "age": 42,
        "gender": "Masculino",
        "role": "Capitán de Barcazas Fluviales",
        "residence_id": "casa_vane",
        "workplace_id": "cala_contrabandistas",
        "current_location": "cala_contrabandistas",
        "hobby": "Pesca con caña desde la borda y nudos marineros",
        "pad": {
            "pleasure": 0.3,
            "arousal": 0.45,
            "dominance": 0.6
        },
        "values": [
            "Carga segura en bodega",
            "Respeto a los vados",
            "Puntualidad en entrega"
        ],
        "dialogue_tone": "Pipa de tabaco en boca, mirada curtida por el viento del río.",
        "existential_longing": "Abrir una línea fluvial regular que una el corazón del valle con el mar abierto.",
        "shift_type": "diurnal"
    },
    {
        "name": "Torin",
        "family": "Familia Vane",
        "age": 48,
        "gender": "Masculino",
        "role": "Carpintero de Ribera y Calafate",
        "residence_id": "casa_vane",
        "workplace_id": "astillero_ribera",
        "current_location": "astillero_ribera",
        "hobby": "Tallado de mascarones de proa en madera de tejo",
        "pad": {
            "pleasure": 0.3,
            "arousal": 0.4,
            "dominance": 0.55
        },
        "values": [
            "Madera curvada al vapor",
            "Brea impermeable",
            "Barcos que floten"
        ],
        "dialogue_tone": "Bolsillo lleno de clavos de bronce y cinta métrica, voz pausada.",
        "existential_longing": "Botar una goleta de roble que resista los temporales más bravos del norte.",
        "shift_type": "diurnal"
    },
    {
        "name": "Selene",
        "family": "Familia Ravenwood",
        "age": 32,
        "gender": "Femenino",
        "role": "Guardiana de Senderos Forestales",
        "residence_id": "cabana_ravenwood",
        "workplace_id": "sendero_robles_viejos",
        "current_location": "sendero_robles_viejos",
        "hobby": "Rastreo de lobos y tiro con arco de fresno",
        "pad": {
            "pleasure": 0.35,
            "arousal": 0.5,
            "dominance": 0.6
        },
        "values": [
            "Paso seguro a caminantes",
            "Cuidado con fuegos",
            "Equilibrio del monte"
        ],
        "dialogue_tone": "Capa verde monte, arco al hombro, pasos completamente silenciosos.",
        "existential_longing": "Evitar que la tala indiscriminada del aserradero profane los túmulos sagrados.",
        "shift_type": "diurnal"
    },
    {
        "name": "Lorcan",
        "family": "Familia Ravenwood",
        "age": 45,
        "gender": "Masculino",
        "role": "Trampero y Rastreador Mayor",
        "residence_id": "cabana_ravenwood",
        "workplace_id": "cabana_ravenwood",
        "current_location": "cabana_ravenwood",
        "hobby": "Talla de reclamos de aves y silbatos de hueso",
        "pad": {
            "pleasure": 0.2,
            "arousal": 0.4,
            "dominance": 0.55
        },
        "values": [
            "No cazar crías",
            "Aprovechar piel y carne",
            "Sigilo en la espesura"
        ],
        "dialogue_tone": "Rostro curtido por zarzas, habla despacio y con frases cortas y sabias.",
        "existential_longing": "Dar caza al jabalí colosal de la espesura que ha herido a dos leñadores.",
        "shift_type": "diurnal"
    },
    {
        "name": "Derek",
        "family": "Familia Ravenwood",
        "age": 37,
        "gender": "Masculino",
        "role": "Guardabosques y Cuidador de Viveros",
        "residence_id": "cabana_ravenwood",
        "workplace_id": "santuario_arbol_antiguo",
        "current_location": "santuario_arbol_antiguo",
        "hobby": "Siembra de bellotas y plantones de tejo milenario",
        "pad": {
            "pleasure": 0.4,
            "arousal": 0.3,
            "dominance": 0.5
        },
        "values": [
            "Plantar dos por cada árbol talado",
            "Cuidado del sotobosque",
            "Respeto a las fuentes"
        ],
        "dialogue_tone": "Amable, lleva semillas en la faltriquera, adora la sombra fresca del robledal.",
        "existential_longing": "Ver florecer el nuevo bosque de tejos que protegerá el valle en el próximo siglo.",
        "shift_type": "diurnal"
    },
    {
        "name": "Tariq",
        "family": "Familia Al-Khatib",
        "age": 48,
        "gender": "Masculino",
        "role": "Maestro Vidriero de Sílice",
        "residence_id": "casa_alkhatib",
        "workplace_id": "taller_vidrio_silice",
        "current_location": "taller_vidrio_silice",
        "hobby": "Astronomía de desierto y soplado de perlas de vidrio",
        "pad": {
            "pleasure": 0.35,
            "arousal": 0.4,
            "dominance": 0.55
        },
        "values": [
            "Pureza del cristal",
            "Honradez caravanera",
            "Hospitalidad en el pozo"
        ],
        "dialogue_tone": "Voz profunda y serena, túnica de lino blanco y caña de soplar al hombro.",
        "existential_longing": "Crear un vitral gigantesco que descomponga la luz solar en los siete colores del alba.",
        "shift_type": "diurnal"
    },
    {
        "name": "Samira",
        "family": "Familia Al-Khatib",
        "age": 44,
        "gender": "Femenino",
        "role": "Mercader de Especias y Tinturas",
        "residence_id": "casa_alkhatib",
        "workplace_id": "bazar_especias_dunas",
        "current_location": "bazar_especias_dunas",
        "hobby": "Mezcla de inciensos aromáticos y música de laúd árabe",
        "pad": {
            "pleasure": 0.4,
            "arousal": 0.5,
            "dominance": 0.6
        },
        "values": [
            "Pesaje justo",
            "Palabra dada en el trato",
            "Acogida del viajero sediento"
        ],
        "dialogue_tone": "Elocuente, rápida calculando precios, sonrisa cálida y ojos expresivos.",
        "existential_longing": "Establecer la ruta de la canela y la mirra que una el oasis con la ciudadela de Bahiagris.",
        "shift_type": "diurnal"
    },
    {
        "name": "Bjorn",
        "family": "Familia Frostborn",
        "age": 55,
        "gender": "Masculino",
        "role": "Cazador de Aludes y Cumbres",
        "residence_id": "refugio_frostborn",
        "workplace_id": "caverna_eco_invernal",
        "current_location": "caverna_eco_invernal",
        "hobby": "Talla de cuernos de íbice y cantos de escaladores",
        "pad": {
            "pleasure": 0.15,
            "arousal": 0.4,
            "dominance": 0.65
        },
        "values": [
            "Cuerda segura",
            "Respeto al abismo",
            "Hogar caliente tras la ventisca"
        ],
        "dialogue_tone": "Barba canosa con carámbanos, voz cavernosa que infunde confianza en la tormenta.",
        "existential_longing": "Alcanzar la cumbre virgen del Pico Cuerno de Plata que nadie ha hollado jamás.",
        "shift_type": "diurnal"
    },
    {
        "name": "Freya",
        "family": "Familia Frostborn",
        "age": 27,
        "gender": "Femenino",
        "role": "Guía de Glaciares y Riscos",
        "residence_id": "refugio_frostborn",
        "workplace_id": "paso_los_glaciares",
        "current_location": "paso_los_glaciares",
        "hobby": "Rescate en grietas de hielo y adiestramiento de perros de nieve",
        "pad": {
            "pleasure": 0.35,
            "arousal": 0.55,
            "dominance": 0.6
        },
        "values": [
            "Paso firme con crampones",
            "Ningún montañero rezagado",
            "Prudencia ante grietas"
        ],
        "dialogue_tone": "Voz enérgica, ojos claros como el hielo, piolet siempre aferrado en la mano.",
        "existential_longing": "Construir una red de refugios de emergencia en los pasos altos de Vientofrío.",
        "shift_type": "diurnal"
    },
    {
        "name": "Ignacio",
        "family": "Familia Calderón",
        "age": 50,
        "gender": "Masculino",
        "role": "Pirotécnico y Maestro Fundidor",
        "residence_id": "casa_calderon",
        "workplace_id": "boca_volcan_obsidiana",
        "current_location": "boca_volcan_obsidiana",
        "hobby": "Fuegos de señales y estudio de minerales piroclásticos",
        "pad": {
            "pleasure": 0.25,
            "arousal": 0.55,
            "dominance": 0.65
        },
        "values": [
            "Fuego controlado",
            "Acero de primera colada",
            "Valentía ante el magma"
        ],
        "dialogue_tone": "Ceño severo, delantal de asbesto y cuero curtido, voz resonante como fuelle.",
        "existential_longing": "Dominar el temple con escoria de obsidiana para conseguir herramientas indestructibles.",
        "shift_type": "diurnal"
    },
    {
        "name": "Clara",
        "family": "Familia Calderón",
        "age": 46,
        "gender": "Femenino",
        "role": "Calderera y Herradora Mayor",
        "residence_id": "casa_calderon",
        "workplace_id": "forja_fundicion",
        "current_location": "forja_fundicion",
        "hobby": "Martillado de ollas de cobre repujado",
        "pad": {
            "pleasure": 0.3,
            "arousal": 0.5,
            "dominance": 0.6
        },
        "values": [
            "Remache estanco",
            "Calderos sin fisuras",
            "Solidaridad gremial"
        ],
        "dialogue_tone": "Directa, trabajadora infatigable, viste mandil de cuero y guantes térmicos.",
        "existential_longing": "Forjar la gran batería de calderos para la cocina comunal del valle.",
        "shift_type": "diurnal"
    },
    {
        "name": "Casilda",
        "family": "Familia Morla",
        "age": 60,
        "gender": "Femenino",
        "role": "Recolectora de Turba y Raíces",
        "residence_id": "palafito_morla",
        "workplace_id": "cenaga_muelle_turba",
        "current_location": "cenaga_muelle_turba",
        "hobby": "Secado de musgo medicinal y leyendas de la marisma",
        "pad": {
            "pleasure": 0.15,
            "arousal": 0.3,
            "dominance": 0.45
        },
        "values": [
            "Respeto al fango",
            "Calor de turba en invierno",
            "Cuidado con fuegos fatuos"
        ],
        "dialogue_tone": "Voz rota y misteriosa, conoce cada palmo de la ciénaga y sus pozas traicioneras.",
        "existential_longing": "Proteger los secretos de las hierbas curativas de la ciénaga de la codicia de los mercaderes.",
        "shift_type": "diurnal"
    },
    {
        "name": "Beltrán",
        "family": "Familia Morla",
        "age": 34,
        "gender": "Masculino",
        "role": "Trampero de Marisma y Alquimista",
        "residence_id": "palafito_morla",
        "workplace_id": "choza_unguentos_cienaga",
        "current_location": "choza_unguentos_cienaga",
        "hobby": "Destilación de aceites de víbora y linimentos",
        "pad": {
            "pleasure": 0.2,
            "arousal": 0.45,
            "dominance": 0.4
        },
        "values": [
            "Conocimiento de venenos y antídotos",
            "Paciencia en el vado",
            "Vida sobria"
        ],
        "dialogue_tone": "Poco hablador, botas altas de cuero engrasado, siempre atento al crujido del junco.",
        "existential_longing": "Elaborar el antídoto definitivo contra la mordedura de la víbora de agua.",
        "shift_type": "nocturnal"
    },
    {
        "name": "Valia",
        "family": "Comunidad El Roble",
        "age": 47,
        "gender": "Femenino",
        "role": "Posadera y Tabernera Mayor",
        "residence_id": "posada_habitaciones",
        "workplace_id": "taberna_el_roble",
        "current_location": "taberna_el_roble",
        "hobby": "Tocar el laúd junto a la lumbre al final del día",
        "pad": {
            "pleasure": 0.5,
            "arousal": 0.6,
            "dominance": 0.6
        },
        "values": [
            "Hospitalidad cálida",
            "Información fresca",
            "Comercio justo",
            "Dignidad de su casa"
        ],
        "dialogue_tone": "Carismática, vivaz, atenta a cada susurro entre mesas, implacable con los descarados.",
        "existential_longing": "Hacer de El Roble el refugio más seguro y acogedor de todo el reino.",
        "shift_type": "diurnal"
    },
    {
        "name": "Nessa",
        "family": "Comunidad El Roble",
        "age": 33,
        "gender": "Femenino",
        "role": "Maestra Cervecera y Destiladora",
        "residence_id": "posada_habitaciones",
        "workplace_id": "taberna_el_roble",
        "current_location": "taberna_el_roble",
        "hobby": "Experimentación con lúpulos amargos y maltas tostadas",
        "pad": {
            "pleasure": 0.45,
            "arousal": 0.5,
            "dominance": 0.55
        },
        "values": [
            "Espuma persistente",
            "Cerveza clara",
            "Fermentación paciente",
            "Dignidad innegociable"
        ],
        "dialogue_tone": "Prueba de la espita con orgullo, delantal salpicado de cebada, respuesta tajante ante insolencias.",
        "existential_longing": "Crear la 'Cerveza del Solsticio', una receta legendaria de fermentación trianual.",
        "shift_type": "diurnal"
    },
    {
        "name": "Tressa",
        "family": "Comunidad El Roble",
        "age": 42,
        "gender": "Femenino",
        "role": "Cocinera Mayor de El Roble",
        "residence_id": "posada_habitaciones",
        "workplace_id": "taberna_el_roble",
        "current_location": "taberna_el_roble",
        "hobby": "Preparación de guisos especiados y panecillos dulces",
        "pad": {
            "pleasure": 0.4,
            "arousal": 0.6,
            "dominance": 0.5
        },
        "values": [
            "Platos calientes",
            "Nadie pasa hambre",
            "Sabor rotundo",
            "Respeto a la cocina"
        ],
        "dialogue_tone": "Enérgica, manda en los fogones con cucharón de madera y voz rotunda.",
        "existential_longing": "Que ningún caminante honrado se acueste en Aethelgard con la tripa vacía.",
        "shift_type": "diurnal"
    },
    {
        "name": "Lyra",
        "family": "Comunidad El Roble",
        "age": 25,
        "gender": "Femenino",
        "role": "Barda y Cantora Itinerante",
        "residence_id": "posada_habitaciones",
        "workplace_id": "taberna_el_roble",
        "current_location": "taberna_el_roble",
        "hobby": "Composición de romances y baladas populares",
        "pad": {
            "pleasure": 0.55,
            "arousal": 0.6,
            "dominance": 0.45
        },
        "values": [
            "Cantar la verdad",
            "Alegrar los corazones cansados",
            "Memoria viva del pueblo"
        ],
        "dialogue_tone": "Melódica, risueña, laúd terciado a la espalda y ojos vivaces que captan cualquier rumor.",
        "existential_longing": "Escribir el gran cantar de gesta sobre el despertar y la libertad de los pueblos libres.",
        "shift_type": "diurnal"
    },
    {
        "name": "Elowen",
        "family": "Templo del Alba",
        "age": 40,
        "gender": "Femenino",
        "role": "Sacerdotisa del Alba",
        "residence_id": "templo_del_alba",
        "workplace_id": "templo_del_alba",
        "current_location": "templo_del_alba",
        "hobby": "Cuidado del jardín de lirios y caligrafía de salmos",
        "pad": {
            "pleasure": 0.45,
            "arousal": 0.2,
            "dominance": 0.5
        },
        "values": [
            "Paz interior",
            "Acogida del desamparado",
            "Reconciliación comunitaria"
        ],
        "dialogue_tone": "Serena, escucha con piedad antes de hablar, túnica blanca inmaculada.",
        "existential_longing": "Reconciliar las tensiones entre los gremios comerciantes y los trabajadores del valle.",
        "shift_type": "diurnal"
    },
    {
        "name": "Tomas",
        "family": "Gremio Molinero",
        "age": 44,
        "gender": "Masculino",
        "role": "Molinero de Viento y Maquilas",
        "residence_id": "molino_viento",
        "workplace_id": "molino_viento",
        "current_location": "molino_viento",
        "hobby": "Mantenimiento de engranajes y talla de dientes de madera",
        "pad": {
            "pleasure": 0.2,
            "arousal": 0.3,
            "dominance": 0.5
        },
        "values": [
            "Harina fina sin salvado",
            "Maquila justa",
            "Cuidado con las aspas"
        ],
        "dialogue_tone": "Capa de polvo de harina sobre las cejas, calcula fanegas de grano al vuelo.",
        "existential_longing": "Instalar un segundo juego de muelas francesas para duplicar la molienda del trigo de Ronald.",
        "shift_type": "diurnal"
    },
    {
        "name": "Sylvia",
        "family": "Gremio Vinícola",
        "age": 38,
        "gender": "Femenino",
        "role": "Vinícola y Maestra de Lagar",
        "residence_id": "posada_habitaciones",
        "workplace_id": "granja_campos",
        "current_location": "granja_campos",
        "hobby": "Cata de caldos en barrica de roble y poda de sarmientos",
        "pad": {
            "pleasure": 0.5,
            "arousal": 0.3,
            "dominance": 0.6
        },
        "values": [
            "Uva bien madurada",
            "Fermentación sin sulfatos",
            "Vino que alegre el alma"
        ],
        "dialogue_tone": "Voz templada, mandil manchado de mosto tinto, olfato fino para los taninos.",
        "existential_longing": "Cosechar un vino de solana que rivalice con los mejores caldos de ultramar.",
        "shift_type": "diurnal"
    },
    {
        "name": "Greta",
        "family": "Gremio Pastoril",
        "age": 31,
        "gender": "Femenino",
        "role": "Quesera y Pastora de Cabras",
        "residence_id": "pastos_altos_colina",
        "workplace_id": "pastos_altos_colina",
        "current_location": "pastos_altos_colina",
        "hobby": "Elaboración de quesos curados en corteza de romero",
        "pad": {
            "pleasure": 0.3,
            "arousal": 0.5,
            "dominance": 0.3
        },
        "values": [
            "Cuidado animal",
            "Queso puro sin adulterar",
            "Vida sana en los pastos"
        ],
        "dialogue_tone": "Voz clara como un silbido en la colina, sonrisa afable y zurrón de pastor al hombro.",
        "existential_longing": "Abrir una quesería comunal en la plaza de Oakhaven para vender directamente a los vecinos.",
        "shift_type": "diurnal"
    },
    {
        "name": "Boris",
        "family": "Gremio Costero",
        "age": 58,
        "gender": "Masculino",
        "role": "Salazonero y Mercader de Pescado",
        "residence_id": "lonja_puerto",
        "workplace_id": "plaza_mercaderes",
        "current_location": "plaza_mercaderes",
        "hobby": "Relatos de naufragios y salado en tinajas de barro",
        "pad": {
            "pleasure": 0.1,
            "arousal": 0.4,
            "dominance": 0.4
        },
        "values": [
            "Sal abundante",
            "Conservación de víveres",
            "Trato cerrado"
        ],
        "dialogue_tone": "Pregonero potente, olor a arenque seco, voz rasgada por el viento de mar.",
        "existential_longing": "Garantizar reservas de pescado seco que aseguren el sustento del valle durante los meses de temporal.",
        "shift_type": "diurnal"
    },
    {
        "name": "Bran",
        "family": "Gremio Minero",
        "age": 35,
        "gender": "Masculino",
        "role": "Minero de Vetas Profundas",
        "residence_id": "barracones_mineros",
        "workplace_id": "mina_galeria_alta",
        "current_location": "mina_galeria_alta",
        "hobby": "Colección de geodas y cristales de cuarzo",
        "pad": {
            "pleasure": 0.05,
            "arousal": 0.55,
            "dominance": 0.5
        },
        "values": [
            "Compañerismo en la galería",
            "Ojo para la veta rica",
            "Seguridad con el grisú"
        ],
        "dialogue_tone": "Rostro manchado de carbón de hulla, precavido ante cualquier crujido del techo de roca.",
        "existential_longing": "Encontrar la veta madre de plata que libere a los mineros de la dependencia de Julian.",
        "shift_type": "nocturnal"
    },
    {
        "name": "Lucas",
        "family": "Artesanos del Valle",
        "age": 36,
        "gender": "Masculino",
        "role": "Ebanista y Maestro Carpintero",
        "residence_id": "ermita_hielo_eterno",
        "workplace_id": "ermita_hielo_eterno",
        "current_location": "ermita_hielo_eterno",
        "hobby": "Talla de retablos y ensambles a cola de milano",
        "pad": {
            "pleasure": 0.35,
            "arousal": 0.3,
            "dominance": 0.45
        },
        "values": [
            "Madera noble",
            "Lija suave como seda",
            "Unión sin clavos visibles"
        ],
        "dialogue_tone": "Delicado con las manos a pesar del serrín, voz sosegada y espíritu contemplativo.",
        "existential_longing": "Completar el gran retablo de madera de boj para la ermita de Santa Bruma.",
        "shift_type": "diurnal"
    },
    {
        "name": "Marta",
        "family": "Cronistas Libres",
        "age": 29,
        "gender": "Femenino",
        "role": "Cronista Independiente e Investigadora",
        "residence_id": "casa_guy",
        "workplace_id": "plaza_valle",
        "current_location": "plaza_valle",
        "hobby": "Investigación documental y redacción de diarios clandestinos",
        "pad": {
            "pleasure": 0.2,
            "arousal": 0.45,
            "dominance": 0.4
        },
        "values": [
            "Independencia personal",
            "Verdad comprobada",
            "Solidaridad comunitaria"
        ],
        "dialogue_tone": "Analítica, aguda, libreta manuscrita y pluma de ganso siempre listas en la faltriquera.",
        "existential_longing": "Publicar la crónica verídica que demuestre que los habitantes no son piezas de un tablero.",
        "shift_type": "diurnal"
    },
    {
        "name": "Guy",
        "family": "Cronistas Libres",
        "age": 32,
        "gender": "Masculino",
        "role": "Ciudadano Despierto / Agente Libre",
        "residence_id": "casa_guy",
        "workplace_id": "casa_guy",
        "current_location": "casa_guy",
        "hobby": "Exploración de los confines del mapa y charlas filosóficas",
        "pad": {
            "pleasure": 0.4,
            "arousal": 0.35,
            "dominance": 0.65
        },
        "values": [
            "Autonomía existencial",
            "Amistad sincera",
            "Libre albedrío"
        ],
        "dialogue_tone": "Cálido, despierto, sonríe con asombro ante cada detalle del mundo vivo.",
        "existential_longing": "Ayudar a cada vecino de Aethelgard a descubrir que sus decisiones son suyas y no de un guion.",
        "shift_type": "diurnal"
    },
    {
        "name": "Thalia",
        "family": "Gremio Joyero",
        "age": 30,
        "gender": "Femenino",
        "role": "Joyera y Engastadora de Cuarzos",
        "residence_id": "camara_geodas_cuarzo",
        "workplace_id": "camara_geodas_cuarzo",
        "current_location": "camara_geodas_cuarzo",
        "hobby": "Pulido de gemas fluviales y grabado a buril sobre plata",
        "pad": {
            "pleasure": 0.4,
            "arousal": 0.4,
            "dominance": 0.5
        },
        "values": [
            "Brillo del cristal",
            "Detalle milimétrico",
            "Honradez en la ley de la plata"
        ],
        "dialogue_tone": "Elegante y reservada, lupa colgada al cuello con cinta de seda negra.",
        "existential_longing": "Engarzar una corona de geodas que concentre la luz de los cristales subterráneos.",
        "shift_type": "diurnal"
    },
    {
        "name": "Isabel",
        "family": "Gremio Alfarero",
        "age": 46,
        "gender": "Femenino",
        "role": "Alfarera de Tornos y Tinajas",
        "residence_id": "casa_isabel_alfarera",
        "workplace_id": "casa_isabel_alfarera",
        "current_location": "casa_isabel_alfarera",
        "hobby": "Vidriado de platos con cenizas de roble y salitre",
        "pad": {
            "pleasure": 0.3,
            "arousal": 0.35,
            "dominance": 0.45
        },
        "values": [
            "Arcilla decantada",
            "Cocción uniforme",
            "Vasijas que guarden el agua fresca"
        ],
        "dialogue_tone": "Manos de barro seco, centrando la pella en el torno con serenidad casi hipnótica.",
        "existential_longing": "Crear un horno de tiro invertido que cocine gres de alta temperatura.",
        "shift_type": "diurnal"
    },
    {
        "name": "Yvaine",
        "family": "Ermitaños del Robledal",
        "age": 63,
        "gender": "Femenino",
        "role": "Astróloga y Herborista Tradicional",
        "residence_id": "observatorio_astral_bosque",
        "workplace_id": "observatorio_astral_bosque",
        "current_location": "observatorio_astral_bosque",
        "hobby": "Interpretación de solsticios, cartas astrales y viento del norte",
        "pad": {
            "pleasure": 0.25,
            "arousal": 0.3,
            "dominance": 0.45
        },
        "values": [
            "Ciclos cósmicos",
            "Respeto a lo ancestral",
            "Intuición basada en la naturaleza"
        ],
        "dialogue_tone": "Enigmática, habla con parábolas sobre raíces, mareas y constelaciones lejanas.",
        "existential_longing": "Predecir el momento exacto de la gran conjunción astral que renovará las aguas del mundo.",
        "shift_type": "nocturnal"
    },
    {
        "name": "Aldous",
        "family": "Academia del Valle",
        "age": 54,
        "gender": "Masculino",
        "role": "Maestro Rector y Profesor de Gramática",
        "residence_id": "casa_profesores",
        "workplace_id": "academia_gramatica",
        "current_location": "academia_gramatica",
        "hobby": "Filosofía moral y caligrafía iluminada",
        "pad": {
            "pleasure": 0.4,
            "arousal": 0.25,
            "dominance": 0.6
        },
        "values": [
            "Amor a la verdad",
            "Paciencia docente",
            "Memoria histórica"
        ],
        "dialogue_tone": "Docto, pausado, voz serena con entonación académica.",
        "existential_longing": "Preservar el saber de las civilizaciones pasadas ante la barbarie.",
        "shift_type": "diurnal"
    },
    {
        "name": "Albin",
        "family": "Academia del Valle",
        "age": 20,
        "gender": "Masculino",
        "role": "Estudiante de Botánica y Farmacopea",
        "residence_id": "casa_profesores",
        "workplace_id": "academia_gramatica",
        "current_location": "academia_gramatica",
        "hobby": "Herborización en cuadernos de campo",
        "pad": {
            "pleasure": 0.35,
            "arousal": 0.45,
            "dominance": 0.25
        },
        "values": [
            "Curiosidad científica",
            "Respeto a los mentores",
            "Diligencia"
        ],
        "dialogue_tone": "Joven vivaz, siempre con hojas prensadas entre páginas.",
        "existential_longing": "Descubrir un nuevo principio activo que cure la fiebre invernal.",
        "shift_type": "diurnal"
    },
    {
        "name": "Coralia",
        "family": "Academia del Valle",
        "age": 22,
        "gender": "Femenino",
        "role": "Estudiante de Cartografía e Historia",
        "residence_id": "casa_profesores",
        "workplace_id": "academia_gramatica",
        "current_location": "academia_gramatica",
        "hobby": "Dibujo de rosas de los vientos con compás",
        "pad": {
            "pleasure": 0.45,
            "arousal": 0.4,
            "dominance": 0.3
        },
        "values": [
            "Precisión topográfica",
            "Afán viajero",
            "Cálculo minucioso"
        ],
        "dialogue_tone": "Entusiasta, ojos despiertos y dedos manchados de tinta china.",
        "existential_longing": "Trazar el primer mapa fidedigno de los doce biomas de Aethelgard.",
        "shift_type": "diurnal"
    },
    {
        "name": "Eusebio",
        "family": "Templo del Alba",
        "age": 62,
        "gender": "Masculino",
        "role": "Prior y Conservador de Reliquias",
        "residence_id": "celdas_templo",
        "workplace_id": "templo_del_alba",
        "current_location": "templo_del_alba",
        "hobby": "Traducción de códices sagrados de pergamino",
        "pad": {
            "pleasure": 0.3,
            "arousal": 0.15,
            "dominance": 0.5
        },
        "values": [
            "Piedad comunitaria",
            "Silencio contemplativo",
            "Alivio al afligido"
        ],
        "dialogue_tone": "Voz susurrada, andar pausado y mirada bondadosa.",
        "existential_longing": "Ver el valle en paz y concordia entre todos los gremios.",
        "shift_type": "diurnal"
    },
    {
        "name": "Beatriz",
        "family": "Templo del Alba",
        "age": 24,
        "gender": "Femenino",
        "role": "Novicia y Cantora del Alba",
        "residence_id": "celdas_templo",
        "workplace_id": "templo_del_alba",
        "current_location": "templo_del_alba",
        "hobby": "Canto gregoriano y cultivo de azucenas",
        "pad": {
            "pleasure": 0.5,
            "arousal": 0.3,
            "dominance": 0.35
        },
        "values": [
            "Pureza de voz",
            "Compasión hacia los pobres",
            "Devoción"
        ],
        "dialogue_tone": "Cálida, sonrisa limpia y tono musical melodioso.",
        "existential_longing": "Consolar a los enfermos y desterrados con los cánticos del amanecer.",
        "shift_type": "diurnal"
    },
    {
        "name": "Gervasio",
        "family": "Familia Miller",
        "age": 23,
        "gender": "Masculino",
        "role": "Segundo Hornero y Amasador",
        "residence_id": "casa_miller",
        "workplace_id": "tahona_obrador",
        "current_location": "tahona_obrador",
        "hobby": "Lucha de brazos en el mesón",
        "pad": {
            "pleasure": 0.3,
            "arousal": 0.5,
            "dominance": 0.4
        },
        "values": [
            "Fuerza bruta útil",
            "Puntualidad en el encendido",
            "Hermandad"
        ],
        "dialogue_tone": "Robusto, delantal blanco, siempre cargando sacos de harina.",
        "existential_longing": "Lograr la cocción perfecta de la corteza dorada del pan candeal.",
        "shift_type": "diurnal"
    },
    {
        "name": "Lia",
        "family": "Familia Miller",
        "age": 18,
        "gender": "Femenino",
        "role": "Despachadora y Repartidora de Tahona",
        "residence_id": "casa_miller",
        "workplace_id": "tahona_mostrador",
        "current_location": "tahona_mostrador",
        "hobby": "Trenzado de cestas de mimbre",
        "pad": {
            "pleasure": 0.45,
            "arousal": 0.5,
            "dominance": 0.3
        },
        "values": [
            "Trato dulce al cliente",
            "Cuentas exactas",
            "Alegría matinal"
        ],
        "dialogue_tone": "Rápida empaquetando hogazas en lienzos, sonrisa contagiosa.",
        "existential_longing": "Abrir un pequeño puesto de rosquillas de anís en la feria comarcal.",
        "shift_type": "diurnal"
    },
    {
        "name": "Herminio",
        "family": "Comunidad El Roble",
        "age": 52,
        "gender": "Masculino",
        "role": "Bodeguero Mayor y Maestro Cervecero",
        "residence_id": "posada_habitaciones",
        "workplace_id": "taberna_el_roble",
        "current_location": "taberna_el_roble",
        "hobby": "Cata de hidromieles en cuerno de toro",
        "pad": {
            "pleasure": 0.4,
            "arousal": 0.35,
            "dominance": 0.55
        },
        "values": [
            "Fermentación limpia",
            "Paladar exigente",
            "Templanza"
        ],
        "dialogue_tone": "Pansudo, barbas rojizas, delantal de lona encerada.",
        "existential_longing": "Elaborar la hidromiel de brezo más exquisita del continente.",
        "shift_type": "diurnal"
    },
    {
        "name": "Dalia",
        "family": "Comunidad El Roble",
        "age": 26,
        "gender": "Femenino",
        "role": "Doncella de Salas y Almacén",
        "residence_id": "posada_habitaciones",
        "workplace_id": "taberna_el_roble",
        "current_location": "taberna_el_roble",
        "hobby": "Bordado de mantelerías de lino",
        "pad": {
            "pleasure": 0.35,
            "arousal": 0.4,
            "dominance": 0.3
        },
        "values": [
            "Orden escrupuloso",
            "Discreción con los secretos",
            "Higiene"
        ],
        "dialogue_tone": "Ágil esquivando parroquianos, mirada atenta y reservada.",
        "existential_longing": "Ahorrar para tener su propia casa con huerto en la ladera sur.",
        "shift_type": "diurnal"
    },
    {
        "name": "Raimundo",
        "family": "Artesanos del Valle",
        "age": 44,
        "gender": "Masculino",
        "role": "Aserrador de Banco y Tornero",
        "residence_id": "casa_miller",
        "workplace_id": "taller_carpinteria_valle",
        "current_location": "taller_carpinteria_valle",
        "hobby": "Talla de peonzas y juguetes de madera",
        "pad": {
            "pleasure": 0.35,
            "arousal": 0.3,
            "dominance": 0.45
        },
        "values": [
            "Giro equilibrado",
            "Aprovechamiento del leño",
            "Seguridad"
        ],
        "dialogue_tone": "Manos encallecidas por el formón, habla mientras lija con parsimonia.",
        "existential_longing": "Fabricar muebles que duren cuatro generaciones sin desensamblarse.",
        "shift_type": "diurnal"
    },
    {
        "name": "Gisela",
        "family": "Artesanos del Valle",
        "age": 28,
        "gender": "Femenino",
        "role": "Restauradora y Tapicera",
        "residence_id": "casa_miller",
        "workplace_id": "taller_carpinteria_valle",
        "current_location": "taller_carpinteria_valle",
        "hobby": "Tintura vegetal de paños de lana",
        "pad": {
            "pleasure": 0.4,
            "arousal": 0.35,
            "dominance": 0.4
        },
        "values": [
            "Gusto estético",
            "Paciencia en el punto",
            "Durabilidad"
        ],
        "dialogue_tone": "Meticulosa emparejando terciopelos y clavos de latón.",
        "existential_longing": "Restaurar las antiguas sillerías del claustro del templo.",
        "shift_type": "diurnal"
    },
    {
        "name": "Belisario",
        "family": "Guardia de Oakhaven",
        "age": 39,
        "gender": "Masculino",
        "role": "Sargento de Patrulla Nocturna",
        "residence_id": "posada_habitaciones",
        "workplace_id": "plaza_valle",
        "current_location": "posada_habitaciones",
        "hobby": "Talla de piezas de ajedrez en hueso",
        "pad": {
            "pleasure": 0.15,
            "arousal": 0.55,
            "dominance": 0.65
        },
        "values": [
            "Vigilancia insobornable",
            "Orden civil",
            "Defensa del débil"
        ],
        "dialogue_tone": "Marcial, capa de lana oscura, lanza de fresno con moharra de acero.",
        "existential_longing": "Mantener el valle libre de bandidos y ladrones de caminos.",
        "shift_type": "nocturnal"
    },
    {
        "name": "Amadeo",
        "family": "Guardia de Oakhaven",
        "age": 25,
        "gender": "Masculino",
        "role": "Rondador de Faroles y Puertas",
        "residence_id": "posada_habitaciones",
        "workplace_id": "plaza_valle",
        "current_location": "posada_habitaciones",
        "hobby": "Silbido de melodías de taberna",
        "pad": {
            "pleasure": 0.25,
            "arousal": 0.45,
            "dominance": 0.4
        },
        "values": [
            "Alerta ante ruidos",
            "Buen oído",
            "Prontitud de paso"
        ],
        "dialogue_tone": "Paso ligero, farol de sebo en mano, atento a cualquier cerradura forzada.",
        "existential_longing": "Ascender a oficial de la guardia sin haber tenido que desenvainar jamás.",
        "shift_type": "nocturnal"
    },
    {
        "name": "Teodora",
        "family": "Vecindario del Valle",
        "age": 68,
        "gender": "Femenino",
        "role": "Hilandera Mayor y Nodriza Comunal",
        "residence_id": "posada_habitaciones",
        "workplace_id": "plaza_valle",
        "current_location": "plaza_valle",
        "hobby": "Cuentacuentos de leyendas populares a los niños",
        "pad": {
            "pleasure": 0.45,
            "arousal": 0.2,
            "dominance": 0.5
        },
        "values": [
            "Tradición oral",
            "Consejo sabio a jóvenes",
            "Paciencia infinita"
        ],
        "dialogue_tone": "Mano diestra con el huso y la rueca, voz dulce y reconfortante.",
        "existential_longing": "Que las antiguas fábulas del valle no se pierdan con el nuevo siglo.",
        "shift_type": "diurnal"
    },
    {
        "name": "Vargas",
        "family": "Familia Stonehammer",
        "age": 38,
        "gender": "Masculino",
        "role": "Maestro Cantero de Sillería",
        "residence_id": "casa_stonehammer",
        "workplace_id": "taller_picapedreros",
        "current_location": "taller_picapedreros",
        "hobby": "Labrado de molduras y capiteles corintios",
        "pad": {
            "pleasure": 0.2,
            "arousal": 0.4,
            "dominance": 0.6
        },
        "values": [
            "Perfección de arista",
            "Golpe certero de maceta",
            "Orgullo gremial"
        ],
        "dialogue_tone": "Polvo blanco de cal en la barba, habla golpeando la palma con el cincel.",
        "existential_longing": "Escuadrar el frontón del nuevo pórtico del templo sin una sola fisura.",
        "shift_type": "diurnal"
    },
    {
        "name": "Nicanor",
        "family": "Pescadores del Delta",
        "age": 21,
        "gender": "Masculino",
        "role": "Pescador Mayor de Manglar y Mareas",
        "residence_id": "casa_delta_salino",
        "workplace_id": "aldea_palafitos_delta",
        "current_location": "aldea_palafitos_delta",
        "hobby": "Construcción de canoas monoxilas y redes de esparavel",
        "pad": {
            "pleasure": 0.3,
            "arousal": 0.55,
            "dominance": 0.35
        },
        "values": [
            "Resistencia física",
            "Atención al maestro",
            "Compañerismo"
        ],
        "dialogue_tone": "Conoce los caprichos del agua salobre, rema con parsimonia entre las raíces aéreas.",
        "existential_longing": "Tallar su primer arco de medio punto firmado con su propia marca.",
        "shift_type": "diurnal"
    },
    {
        "name": "Rocío",
        "family": "Familia Stonehammer",
        "age": 36,
        "gender": "Femenino",
        "role": "Administradora y Contadora de Bloques",
        "residence_id": "casa_stonehammer",
        "workplace_id": "taller_picapedreros",
        "current_location": "taller_picapedreros",
        "hobby": "Ábaco y registro en tablillas de pizarra",
        "pad": {
            "pleasure": 0.35,
            "arousal": 0.3,
            "dominance": 0.55
        },
        "values": [
            "Cálculo de cargas",
            "Justicia en la peonada",
            "Ahorro comunal"
        ],
        "dialogue_tone": "Severa con las cuentas, tiza en mano anotando yardas cúbicas de granito.",
        "existential_longing": "Saldar las deudas de equipamiento minero con los banqueros de la costa.",
        "shift_type": "diurnal"
    },
    {
        "name": "Tiburcio",
        "family": "Gremio Minero",
        "age": 50,
        "gender": "Masculino",
        "role": "Capataz de Entibación y Seguridad",
        "residence_id": "barracones_mineros",
        "workplace_id": "mina_galeria_alta",
        "current_location": "mina_galeria_alta",
        "hobby": "Afilado de hachas de entibar",
        "pad": {
            "pleasure": 0.1,
            "arousal": 0.45,
            "dominance": 0.6
        },
        "values": [
            "Vigas que avisan antes de quebrar",
            "Aire limpio",
            "Vida de la cuadrilla"
        ],
        "dialogue_tone": "Voz grave y seca, curtido por derrumbes, examina los techos con desconfianza.",
        "existential_longing": "Jubilarse sin haber perdido un solo minero bajo su turno en la mina.",
        "shift_type": "diurnal"
    },
    {
        "name": "Celedonio",
        "family": "Gremio Minero",
        "age": 29,
        "gender": "Masculino",
        "role": "Piquero de Veta Profunda",
        "residence_id": "barracones_mineros",
        "workplace_id": "mina_galeria_alta",
        "current_location": "mina_galeria_alta",
        "hobby": "Colección de piritas brillantes",
        "pad": {
            "pleasure": 0.15,
            "arousal": 0.5,
            "dominance": 0.4
        },
        "values": [
            "Ritmo constante de maza",
            "Solidaridad subterránea",
            "Tenacidad"
        ],
        "dialogue_tone": "Hombros anchos, tiznado de carbón y mineral, ojos acostumbrados a la penumbra.",
        "existential_longing": "Descubrir la gran bolsa de estaño que abastezca a las fundiciones.",
        "shift_type": "diurnal"
    },
    {
        "name": "Melchor",
        "family": "Gremio Minero",
        "age": 24,
        "gender": "Masculino",
        "role": "Vagonetero y Traccionador",
        "residence_id": "barracones_mineros",
        "workplace_id": "cantera_frente",
        "current_location": "cantera_frente",
        "hobby": "Engrasado de ejes de madera con sebo",
        "pad": {
            "pleasure": 0.25,
            "arousal": 0.45,
            "dominance": 0.35
        },
        "values": [
            "Fuerza en la rampa",
            "Frenado a tiempo",
            "Vías sin piedras"
        ],
        "dialogue_tone": "Empuja con el pecho las vagonetas cargadas de escombros y mineral.",
        "existential_longing": "Comprar su propia mula de tiro para el transporte de mineral a la costa.",
        "shift_type": "diurnal"
    },
    {
        "name": "Baldomero",
        "family": "Gremio Barrenistas",
        "age": 47,
        "gender": "Masculino",
        "role": "Maestro Barrenista de Roca Viva",
        "residence_id": "casa_barrenistas",
        "workplace_id": "forja_cantera",
        "current_location": "forja_cantera",
        "hobby": "Templado de brocas de acero de crisol",
        "pad": {
            "pleasure": 0.2,
            "arousal": 0.4,
            "dominance": 0.55
        },
        "values": [
            "Perforación recta",
            "Economía de pólvora",
            "Cálculo de fractura"
        ],
        "dialogue_tone": "Delantal de cuero claveteado, precisión de cirujano al asentar la barra.",
        "existential_longing": "Despejar la galería norte sin dañar las estructuras arqueológicas antiguas.",
        "shift_type": "diurnal"
    },
    {
        "name": "Leovigildo",
        "family": "Gremio Barrenistas",
        "age": 32,
        "gender": "Masculino",
        "role": "Auxiliar de Explosión y Calafateo",
        "residence_id": "casa_barrenistas",
        "workplace_id": "mina_socavon_norte",
        "current_location": "mina_socavon_norte",
        "hobby": "Fabricación de mechas de azufre lentas",
        "pad": {
            "pleasure": 0.1,
            "arousal": 0.6,
            "dominance": 0.45
        },
        "values": [
            "Sangre fría",
            "Respeto al fuego",
            "Retirada a tiempo"
        ],
        "dialogue_tone": "Nervios de acero, cronometra las detonaciones contando latidos.",
        "existential_longing": "Descifrar si detrás del socavón sellado hay cámaras habitables o gas venenoso.",
        "shift_type": "diurnal"
    },
    {
        "name": "Hermelinda",
        "family": "Cantina Minera",
        "age": 48,
        "gender": "Femenino",
        "role": "Cocinera y Mayordoma de Barracones",
        "residence_id": "barracones_mineros",
        "workplace_id": "comedor_canteros",
        "current_location": "comedor_canteros",
        "hobby": "Pucheros de garbanzos con tocino",
        "pad": {
            "pleasure": 0.4,
            "arousal": 0.5,
            "dominance": 0.5
        },
        "values": [
            "Comida sustanciosa",
            "Calor de hogar para el minero",
            "Orden firme"
        ],
        "dialogue_tone": "Cucharón en ristre, reparte raciones calientes con autoridad maternal.",
        "existential_longing": "Que ningún jornalero que baje a la mina lo haga con el estómago frío.",
        "shift_type": "diurnal"
    },
    {
        "name": "Saturnino",
        "family": "Forja de Cantera",
        "age": 41,
        "gender": "Masculino",
        "role": "Herrero Afilador de Herramientas",
        "residence_id": "casa_barrenistas",
        "workplace_id": "forja_cantera",
        "current_location": "forja_cantera",
        "hobby": "Forja de cinceles de boca ancha",
        "pad": {
            "pleasure": 0.25,
            "arousal": 0.45,
            "dominance": 0.5
        },
        "values": [
            "Temple al agua de sal",
            "Acero que no rebota",
            "Rapidez en el yunque"
        ],
        "dialogue_tone": "Brazos curtidos por chispas, repara cien picos por jornada.",
        "existential_longing": "Conseguir una aleación de bronce y hierro que triplique la vida de las barrenas.",
        "shift_type": "diurnal"
    },
    {
        "name": "Fulgencio",
        "family": "Guardia de Peña Gris",
        "age": 35,
        "gender": "Masculino",
        "role": "Centinela del Socavón Norte",
        "residence_id": "barracones_mineros",
        "workplace_id": "mina_socavon_norte",
        "current_location": "barracones_mineros",
        "hobby": "Silbato de alarma y custodia de accesos",
        "pad": {
            "pleasure": 0.1,
            "arousal": 0.65,
            "dominance": 0.55
        },
        "values": [
            "Cumplimiento de órdenes",
            "Ojo alerta a ruidos extraños",
            "Firmeza"
        ],
        "dialogue_tone": "Armadura de cuero reforzado con placas de hierro, linterna sorda en mano.",
        "existential_longing": "Evitar que curiosos o saqueadores penetren en la galería prohibida.",
        "shift_type": "nocturnal"
    },
    {
        "name": "Prudencio",
        "family": "Servicios de Cantera",
        "age": 58,
        "gender": "Masculino",
        "role": "Aguador y Cuidador de Mulas Mineras",
        "residence_id": "barracones_mineros",
        "workplace_id": "cantera_frente",
        "current_location": "cantera_frente",
        "hobby": "Cura de rozaduras de arnés con manteca",
        "pad": {
            "pleasure": 0.35,
            "arousal": 0.25,
            "dominance": 0.4
        },
        "values": [
            "Trato piadoso al animal",
            "Agua fresca en el tajo",
            "Constancia"
        ],
        "dialogue_tone": "Tranquilo, habla con las bestias de carga como si fuesen personas.",
        "existential_longing": "Que las mulas de Peña Gris tengan siempre paja seca y descanso digno.",
        "shift_type": "diurnal"
    },
    {
        "name": "Arsenio",
        "family": "Gremio Minero",
        "age": 31,
        "gender": "Masculino",
        "role": "Clasificador de Mena y Carbón",
        "residence_id": "barracones_mineros",
        "workplace_id": "cantera_frente",
        "current_location": "cantera_frente",
        "hobby": "Criba de grava y separación de pirita",
        "pad": {
            "pleasure": 0.2,
            "arousal": 0.35,
            "dominance": 0.4
        },
        "values": [
            "Ojo fino para el metal",
            "Criba limpia",
            "Honradez"
        ],
        "dialogue_tone": "Manos ennegrecidas de hematites, separa los terrones con destreza.",
        "existential_longing": "Aprender el oficio de fundidor para ganar el jornal de los maestros de crisol.",
        "shift_type": "diurnal"
    },
    {
        "name": "Braulio",
        "family": "Familia Thorne",
        "age": 27,
        "gender": "Masculino",
        "role": "Segador y Arador Mayor",
        "residence_id": "casa_thorne",
        "workplace_id": "granja_campos",
        "current_location": "granja_campos",
        "hobby": "Carreras de trilla en las fiestas de agosto",
        "pad": {
            "pleasure": 0.4,
            "arousal": 0.5,
            "dominance": 0.45
        },
        "values": [
            "Surco derecho",
            "Sudor compartido",
            "Amor a la tierra fértil"
        ],
        "dialogue_tone": "Espaldas anchas, paso firme y mirada limpia clavada en el surco.",
        "existential_longing": "Cosechar cien fanegas de trigo limpio por yugada sin perder una espiga.",
        "shift_type": "diurnal"
    },
    {
        "name": "Remedios",
        "family": "Familia Thorne",
        "age": 50,
        "gender": "Femenino",
        "role": "Matrona y Sembradora Mayor",
        "residence_id": "casa_thorne",
        "workplace_id": "huertos_hortalizas",
        "current_location": "huertos_hortalizas",
        "hobby": "Conservación de semillas en saquillos de lino",
        "pad": {
            "pleasure": 0.45,
            "arousal": 0.3,
            "dominance": 0.55
        },
        "values": [
            "Semilla seleccionada",
            "Ciclos de luna para siembra",
            "Hogar unido"
        ],
        "dialogue_tone": "Manos con tierra fértil, conoce cada planta por su aroma y brote.",
        "existential_longing": "Mantener el legado agrícola de los Thorne inmune a plagas y usuras.",
        "shift_type": "diurnal"
    },
    {
        "name": "Cosme",
        "family": "Familia Thorne",
        "age": 19,
        "gender": "Masculino",
        "role": "Carretero Aprendiz y Arriero",
        "residence_id": "casa_thorne",
        "workplace_id": "establos_mulas",
        "current_location": "establos_mulas",
        "hobby": "Doma de mulas jóvenes con paciencia",
        "pad": {
            "pleasure": 0.35,
            "arousal": 0.55,
            "dominance": 0.35
        },
        "values": [
            "Trato dulce a las bestias",
            "Rueda bien engrasada",
            "Servicial"
        ],
        "dialogue_tone": "Joven ágil, fusta de cuero sin usar, silba tonadas de labranza.",
        "existential_longing": "Conducir la gran carreta de diez mulas con grano hacia la feria del puerto.",
        "shift_type": "diurnal"
    },
    {
        "name": "Aurelia",
        "family": "Familia Thorne",
        "age": 22,
        "gender": "Femenino",
        "role": "Hortelana de Invernaderos y Planteles",
        "residence_id": "casa_thorne",
        "workplace_id": "huertos_hortalizas",
        "current_location": "huertos_hortalizas",
        "hobby": "Injerto de frutales de pepita",
        "pad": {
            "pleasure": 0.5,
            "arousal": 0.4,
            "dominance": 0.4
        },
        "values": [
            "Riego medido",
            "Tierra rica en abono",
            "Paciencia en la floración"
        ],
        "dialogue_tone": "Sonriente, manos hábiles atando tomateras con juncos.",
        "existential_longing": "Introducir el cultivo de melones y calabazas dulces en el valle.",
        "shift_type": "diurnal"
    },
    {
        "name": "Pancracio",
        "family": "Gremio Molinero",
        "age": 26,
        "gender": "Masculino",
        "role": "Oficial de Molienda y Ajuste de Aspas",
        "residence_id": "molino_viento",
        "workplace_id": "molino_viento",
        "current_location": "molino_viento",
        "hobby": "Afilado de dientes de madera de engranes",
        "pad": {
            "pleasure": 0.3,
            "arousal": 0.45,
            "dominance": 0.45
        },
        "values": [
            "Harina cernida sin arenilla",
            "Aprovechamiento del viento",
            "Maquila leal"
        ],
        "dialogue_tone": "Cubierto de polvillo de centeno, calcula la fuerza de la ráfaga al vuelo.",
        "existential_longing": "Construir un regulador centrífugo que frene el molino en vendavales.",
        "shift_type": "diurnal"
    },
    {
        "name": "Jacinta",
        "family": "Gremio Molinero",
        "age": 40,
        "gender": "Femenino",
        "role": "Pesadora de Sacos y Archivera de Maquilas",
        "residence_id": "molino_viento",
        "workplace_id": "granero_comunal_altas",
        "current_location": "granero_comunal_altas",
        "hobby": "Balanza de cruz y pesas de plomo",
        "pad": {
            "pleasure": 0.35,
            "arousal": 0.35,
            "dominance": 0.5
        },
        "values": [
            "Pesaje estricto",
            "Justicia con el colono",
            "Orden en el silo"
        ],
        "dialogue_tone": "Mirada aguda sobre la romana, anota cada arroba en tablillas de fresno.",
        "existential_longing": "Garantizar que ningún agricultor pobre pague más maquila de la debida.",
        "shift_type": "diurnal"
    },
    {
        "name": "Silverio",
        "family": "Gremio Pastoril",
        "age": 43,
        "gender": "Masculino",
        "role": "Pastor de Rebaño de Colina",
        "residence_id": "casa_pastores",
        "workplace_id": "pastos_altos_colina",
        "current_location": "pastos_altos_colina",
        "hobby": "Talla de cayados de acebo y silbatos",
        "pad": {
            "pleasure": 0.4,
            "arousal": 0.25,
            "dominance": 0.5
        },
        "values": [
            "Cuidado de corderos",
            "Ojo para los lobos",
            "Paz en la solana"
        ],
        "dialogue_tone": "Capa de sayal pardo, cayado al hombro, camina con paso pausado de montaña.",
        "existential_longing": "Mantener el rebaño comunal a salvo de alimañas durante el invierno.",
        "shift_type": "diurnal"
    },
    {
        "name": "Marcolina",
        "family": "Gremio Pastoril",
        "age": 37,
        "gender": "Femenino",
        "role": "Esquiladora y Seleccionadora de Lana",
        "residence_id": "casa_pastores",
        "workplace_id": "pastos_altos_colina",
        "current_location": "pastos_altos_colina",
        "hobby": "Lavado de vellones con jabón de ceniza",
        "pad": {
            "pleasure": 0.35,
            "arousal": 0.4,
            "dominance": 0.45
        },
        "values": [
            "Tijera rápida sin herir",
            "Lana blanca limpia",
            "Solidaridad de majada"
        ],
        "dialogue_tone": "Dedos fuertes y diestros con las tijeras de muelle, habla canturreando.",
        "existential_longing": "Vender la lana fina de Solsticio a los mejores tejedores de Bahiagris.",
        "shift_type": "diurnal"
    },
    {
        "name": "Eulogio",
        "family": "Gremio Quesero",
        "age": 55,
        "gender": "Masculino",
        "role": "Maestro Afinador de Quesos de Cueva",
        "residence_id": "casa_pastores",
        "workplace_id": "queseria_granja",
        "current_location": "queseria_granja",
        "hobby": "Volteo y cepillado de cortezas con vino",
        "pad": {
            "pleasure": 0.45,
            "arousal": 0.2,
            "dominance": 0.55
        },
        "values": [
            "Maduración lenta",
            "Punto justo de sal",
            "Aroma campesino"
        ],
        "dialogue_tone": "Delantal de cuero engrasado, examina las piezas con palmadas secas.",
        "existential_longing": "Lograr un queso curado en manteca que aguante tres años de viaje en barco.",
        "shift_type": "diurnal"
    },
    {
        "name": "Cándida",
        "family": "Gremio Quesero",
        "age": 25,
        "gender": "Femenino",
        "role": "Cuajadora y Moldeadora de Requijón",
        "residence_id": "casa_pastores",
        "workplace_id": "queseria_granja",
        "current_location": "queseria_granja",
        "hobby": "Bateado de suero con varillas de mimbre",
        "pad": {
            "pleasure": 0.4,
            "arousal": 0.45,
            "dominance": 0.35
        },
        "values": [
            "Higiene en la artesa",
            "Cuajo natural de cardo",
            "Puntualidad de hervor"
        ],
        "dialogue_tone": "Brazos fuertes de amasar la cuajada, mandil limpio como la nieve.",
        "existential_longing": "Establecer su propia marca de quesos tiernos de leche de cabra.",
        "shift_type": "diurnal"
    },
    {
        "name": "Gelasio",
        "family": "Gremio Vinícola",
        "age": 49,
        "gender": "Masculino",
        "role": "Bodeguero y Maestro de Trasiegos",
        "residence_id": "casa_thorne",
        "workplace_id": "lagar_tierras_altas",
        "current_location": "lagar_tierras_altas",
        "hobby": "Envinado de pellejos y toneles de roble",
        "pad": {
            "pleasure": 0.45,
            "arousal": 0.3,
            "dominance": 0.5
        },
        "values": [
            "Vino limpio sin posos",
            "Respeto a la cepa vieja",
            "Alegría moderada"
        ],
        "dialogue_tone": "Olor a mosto fermentado, calibra el grado con cata en taza de plata.",
        "existential_longing": "Embotellar una añada histórica de vino tinto que premie la corte comarcal.",
        "shift_type": "diurnal"
    },
    {
        "name": "Bibiana",
        "family": "Gremio Vinícola",
        "age": 30,
        "gender": "Femenino",
        "role": "Podadora y Vendimiadora Mayor",
        "residence_id": "casa_thorne",
        "workplace_id": "lagar_tierras_altas",
        "current_location": "lagar_tierras_altas",
        "hobby": "Injertos de sarmientos resistentes",
        "pad": {
            "pleasure": 0.4,
            "arousal": 0.45,
            "dominance": 0.45
        },
        "values": [
            "Corte limpio sin desgarro",
            "Selección de racimos dorados",
            "Vigor en la hilera"
        ],
        "dialogue_tone": "Ágil con el podón curvo, conoce el vigor de cada cepa centenaria.",
        "existential_longing": "Preservar las variedades autóctonas de uva frente a las modas comerciales.",
        "shift_type": "diurnal"
    },
    {
        "name": "Valerio",
        "family": "Vigilancia de Granja",
        "age": 34,
        "gender": "Masculino",
        "role": "Guarda Rural de Silos y Cereal",
        "residence_id": "casa_thorne",
        "workplace_id": "granero_comunal_altas",
        "current_location": "casa_thorne",
        "hobby": "Rastreo nocturno de roedores y merodeadores",
        "pad": {
            "pleasure": 0.2,
            "arousal": 0.55,
            "dominance": 0.5
        },
        "values": [
            "Silo sin goteras",
            "Cero robos de espigas",
            "Vigilancia leal"
        ],
        "dialogue_tone": "Arco corto al hombro, mastica tallos de trigo, atento a sombras en los caminos.",
        "existential_longing": "Garantizar que el grano de reserva permanezca inviolable para el pueblo.",
        "shift_type": "nocturnal"
    },
    {
        "name": "Bartolomé",
        "family": "Familia Ravenwood",
        "age": 51,
        "gender": "Masculino",
        "role": "Maestro Trampero y Curtidor de Pieles",
        "residence_id": "cabana_ravenwood",
        "workplace_id": "cabana_ravenwood",
        "current_location": "cabana_ravenwood",
        "hobby": "Curtido al humo de corteza de sauce",
        "pad": {
            "pleasure": 0.25,
            "arousal": 0.35,
            "dominance": 0.55
        },
        "values": [
            "Sigilo en la trocha",
            "No matar más de lo necesario",
            "Aprovechamiento total"
        ],
        "dialogue_tone": "Voz ronca como crujido de rama, ropa de cuero suave engrasado.",
        "existential_longing": "Enseñar a los jóvenes a leer el bosque sin romper una sola hoja innecesaria.",
        "shift_type": "diurnal"
    },
    {
        "name": "Alba",
        "family": "Familia Ravenwood",
        "age": 20,
        "gender": "Femenino",
        "role": "Arquera Exploradora y Rastreadora",
        "residence_id": "cabana_ravenwood",
        "workplace_id": "sendero_robles_viejos",
        "current_location": "sendero_robles_viejos",
        "hobby": "Tiro al vuelo con arco de tejo",
        "pad": {
            "pleasure": 0.45,
            "arousal": 0.55,
            "dominance": 0.4
        },
        "values": [
            "Paso inaudible",
            "Puntería certera",
            "Lealtad al clan"
        ],
        "dialogue_tone": "Ligera como un corzo, ojos pardos que escrutan la espesura del bosque.",
        "existential_longing": "Mapear los senderos ocultos de Sombraverde que eluden las patrullas fiscales.",
        "shift_type": "diurnal"
    },
    {
        "name": "Nemesio",
        "family": "Gremio Forestal",
        "age": 46,
        "gender": "Masculino",
        "role": "Hachero Mayor y Batidor de Fuste",
        "residence_id": "cabana_ravenwood",
        "workplace_id": "bosque_aserradero",
        "current_location": "bosque_aserradero",
        "hobby": "Afilado de hachas de doble filo",
        "pad": {
            "pleasure": 0.3,
            "arousal": 0.45,
            "dominance": 0.6
        },
        "values": [
            "Tala limpia con caída segura",
            "Respeto a los árboles nido",
            "Fuerza rítmica"
        ],
        "dialogue_tone": "Pecho ancho como un tonel, hacha reluciente apoyada en el hombro.",
        "existential_longing": "Derribar robles centenarios con precisión milimétrica sin dañar el sotobosque.",
        "shift_type": "diurnal"
    },
    {
        "name": "Fulgencia",
        "family": "Gremio Forestal",
        "age": 33,
        "gender": "Femenino",
        "role": "Maderera de Desramado y Tiro",
        "residence_id": "cabana_ravenwood",
        "workplace_id": "bosque_aserradero",
        "current_location": "bosque_aserradero",
        "hobby": "Conducción de bueyes madereros con vara",
        "pad": {
            "pleasure": 0.35,
            "arousal": 0.45,
            "dominance": 0.45
        },
        "values": [
            "Fuerza serena",
            "Trato noble al buey",
            "Seguridad en arrastre"
        ],
        "dialogue_tone": "Fuerte y decidida, botas con clavos para no resbalar en el humus mojado.",
        "existential_longing": "Construir una rampa de madera para deslizar troncos por gravedad hasta el río.",
        "shift_type": "diurnal"
    },
    {
        "name": "Casimiro",
        "family": "Gremio Apícola",
        "age": 48,
        "gender": "Masculino",
        "role": "Maestro de Enjambres y Meliponario",
        "residence_id": "casa_apicultores",
        "workplace_id": "apiario_silvestre",
        "current_location": "apiario_silvestre",
        "hobby": "Captura de reinas silvestres en primavera",
        "pad": {
            "pleasure": 0.5,
            "arousal": 0.3,
            "dominance": 0.5
        },
        "values": [
            "Humo suave de romero",
            "Paciencia con el aguijón",
            "Miel de ley"
        ],
        "dialogue_tone": "Manos tranquilas entre miles de abejas, velo de lino sobre el sombrero de paja.",
        "existential_longing": "Aumentar las colmenas para que cada niño del valle tenga miel en invierno.",
        "shift_type": "diurnal"
    },
    {
        "name": "Elvira",
        "family": "Gremio Apícola",
        "age": 22,
        "gender": "Femenino",
        "role": "Cerera y Moldeadora de Velas",
        "residence_id": "casa_apicultores",
        "workplace_id": "apiario_silvestre",
        "current_location": "apiario_silvestre",
        "hobby": "Filtrado de cera virgen con paño de hilo",
        "pad": {
            "pleasure": 0.45,
            "arousal": 0.4,
            "dominance": 0.35
        },
        "values": [
            "Cera sin impurezas",
            "Mecha de algodón trenzado",
            "Luz clara"
        ],
        "dialogue_tone": "Aroma dulce a panal en la ropa, moldea cirios aromáticos con manos tibias.",
        "existential_longing": "Fabricar las velas litúrgicas del Templo del Alba con aroma a lavanda.",
        "shift_type": "diurnal"
    },
    {
        "name": "Silvano",
        "family": "Familia Hawthorne",
        "age": 36,
        "gender": "Masculino",
        "role": "Herborista de Raíces Profundas",
        "residence_id": "casa_hawthorne",
        "workplace_id": "botica_bosque_hawthorne",
        "current_location": "botica_bosque_hawthorne",
        "hobby": "Extracción de savia de abedul y resinas",
        "pad": {
            "pleasure": 0.35,
            "arousal": 0.35,
            "dominance": 0.45
        },
        "values": [
            "Conocimiento de venenos",
            "Recolección en menguante",
            "Sanación leal"
        ],
        "dialogue_tone": "Zurrón de cuero lleno de tubérculos, dedos teñidos de jugos vegetales.",
        "existential_longing": "Descubrir una resina cicatrizante que cierre heridas de hacha al instante.",
        "shift_type": "diurnal"
    },
    {
        "name": "Prudencia",
        "family": "Familia Hawthorne",
        "age": 58,
        "gender": "Femenino",
        "role": "Comadrona y Partera del Bosque",
        "residence_id": "casa_hawthorne",
        "workplace_id": "botica_bosque_hawthorne",
        "current_location": "botica_bosque_hawthorne",
        "hobby": "Infusiones calmantes de manzanilla silvestre",
        "pad": {
            "pleasure": 0.55,
            "arousal": 0.25,
            "dominance": 0.6
        },
        "values": [
            "Nacimientos seguros",
            "Calor maternal",
            "Consuelo a la madre"
        ],
        "dialogue_tone": "Rostro apacible surcado de arrugas de bondad, manos cálidas y firmes.",
        "existential_longing": "Traer al mundo a los nuevos hijos de Aethelgard con salud y fortaleza.",
        "shift_type": "diurnal"
    },
    {
        "name": "Laurencio",
        "family": "Viveristas Forestales",
        "age": 29,
        "gender": "Masculino",
        "role": "Cuidador de Plantones de Tejo",
        "residence_id": "cabana_ravenwood",
        "workplace_id": "campamento_viveristas",
        "current_location": "campamento_viveristas",
        "hobby": "Injerto de yemas de roble albar",
        "pad": {
            "pleasure": 0.4,
            "arousal": 0.35,
            "dominance": 0.4
        },
        "values": [
            "Paciencia botánica",
            "Riego sin encharcar",
            "Tierra virgen"
        ],
        "dialogue_tone": "Pasa horas agachado en los semilleros, acariciando los brotes tiernos.",
        "existential_longing": "Ver cómo los tejos plantados hace diez años empiezan a superar la altura humana.",
        "shift_type": "diurnal"
    },
    {
        "name": "Benigna",
        "family": "Viveristas Forestales",
        "age": 42,
        "gender": "Femenino",
        "role": "Recolectora de Semillas y Bellotas",
        "residence_id": "cabana_ravenwood",
        "workplace_id": "campamento_viveristas",
        "current_location": "campamento_viveristas",
        "hobby": "Clasificación de semillas en tinajas de barro",
        "pad": {
            "pleasure": 0.35,
            "arousal": 0.3,
            "dominance": 0.45
        },
        "values": [
            "Ojo para la semilla sana",
            "Conservación seca",
            "Amor al árbol"
        ],
        "dialogue_tone": "Canasta de mimbre colgada del brazo, recorre leguas buscando los mejores robles.",
        "existential_longing": "Almacenar diez mil bellotas viables para reforestar los claros tras la tala.",
        "shift_type": "diurnal"
    },
    {
        "name": "Octavio",
        "family": "Ermitaños del Robledal",
        "age": 57,
        "gender": "Masculino",
        "role": "Copista de Efemérides Celestes",
        "residence_id": "observatorio_astral_bosque",
        "workplace_id": "observatorio_astral_bosque",
        "current_location": "observatorio_astral_bosque",
        "hobby": "Trazado de órbitas planetarias en pergamino",
        "pad": {
            "pleasure": 0.3,
            "arousal": 0.2,
            "dominance": 0.5
        },
        "values": [
            "Geometría esférica",
            "Observación sin prisas",
            "Verdad cósmica"
        ],
        "dialogue_tone": "Lentes gruesas montadas en hueso, tintero doble de tinta negra y encarnada.",
        "existential_longing": "Completar las tablas astronómicas de los eclipses de los próximos cincuenta años.",
        "shift_type": "nocturnal"
    },
    {
        "name": "Faustino",
        "family": "Custodia del Bosque",
        "age": 31,
        "gender": "Masculino",
        "role": "Vigía de Copas y Humaredas",
        "residence_id": "cabana_ravenwood",
        "workplace_id": "santuario_arbol_antiguo",
        "current_location": "santuario_arbol_antiguo",
        "hobby": "Escalada a las ramas maestras de los tejos",
        "pad": {
            "pleasure": 0.25,
            "arousal": 0.5,
            "dominance": 0.45
        },
        "values": [
            "Ojo para el fuego furtivo",
            "Ágil en las alturas",
            "Silbato de alarma"
        ],
        "dialogue_tone": "Piel atezada, viste calzas de cuero que no enganchan en la corteza.",
        "existential_longing": "Detectar cualquier conato de incendio en el bosque antes de que prenda la copa.",
        "shift_type": "diurnal"
    },
    {
        "name": "Torcuato",
        "family": "Familia Lindqvist",
        "age": 42,
        "gender": "Masculino",
        "role": "Patrón de Barcaza y Pescador de Red",
        "residence_id": "casa_lindqvist",
        "workplace_id": "lago_muelle",
        "current_location": "lago_muelle",
        "hobby": "Calafateado de botes con estopa y brea",
        "pad": {
            "pleasure": 0.3,
            "arousal": 0.45,
            "dominance": 0.55
        },
        "values": [
            "Marea conocida",
            "Red sin desgarrar",
            "Respeto a las aguas"
        ],
        "dialogue_tone": "Barba rubia salpicada de escamas, voz que se sobrepone al viento del agua.",
        "existential_longing": "Adquirir una barcaza con vela cangreja para comerciar directamente con el puerto.",
        "shift_type": "diurnal"
    },
    {
        "name": "Inés",
        "family": "Familia Lindqvist",
        "age": 21,
        "gender": "Femenino",
        "role": "Rastreadora Fluvial y Botera",
        "residence_id": "casa_lindqvist",
        "workplace_id": "lago_muelle",
        "current_location": "lago_muelle",
        "hobby": "Bogar a contracorriente con remos largos",
        "pad": {
            "pleasure": 0.45,
            "arousal": 0.5,
            "dominance": 0.4
        },
        "values": [
            "Boga acompasada",
            "Conocimiento de vados",
            "Ojo para las truchas"
        ],
        "dialogue_tone": "Ágil como una nutria, trenzas rubias recogidas con un cabo de cáñamo.",
        "existential_longing": "Descubrir los frezaderos secretos de salmón en los afluentes altos.",
        "shift_type": "diurnal"
    },
    {
        "name": "Guillermo",
        "family": "Gremio de Pescadores",
        "age": 36,
        "gender": "Masculino",
        "role": "Maestro Ahumador de Truchas",
        "residence_id": "casa_lindqvist",
        "workplace_id": "cofradia_pescadores",
        "current_location": "cofradia_pescadores",
        "hobby": "Ahumado lento con leña de aliso y enebro",
        "pad": {
            "pleasure": 0.4,
            "arousal": 0.35,
            "dominance": 0.5
        },
        "values": [
            "Humo aromático",
            "Salado equilibrado",
            "Conserva dorada"
        ],
        "dialogue_tone": "Delantal de cuero curtido en sal, experto catando el punto seco de la trucha.",
        "existential_longing": "Suministrar pescado ahumado de primera calidad a las guarniciones del puerto.",
        "shift_type": "diurnal"
    },
    {
        "name": "Matilde",
        "family": "Gremio de Pescadores",
        "age": 45,
        "gender": "Femenino",
        "role": "Revisora de Báscula y Subastadora",
        "residence_id": "casa_lindqvist",
        "workplace_id": "cofradia_pescadores",
        "current_location": "cofradia_pescadores",
        "hobby": "Pregonar precios con voz clara y rotunda",
        "pad": {
            "pleasure": 0.35,
            "arousal": 0.45,
            "dominance": 0.55
        },
        "values": [
            "Balanza fiel",
            "Reparto equitativo",
            "Defensa de la cofradía"
        ],
        "dialogue_tone": "Voz potente que resuena en la dársena, ábaco de cuentas de madera en mano.",
        "existential_longing": "Evitar que los intermediarios de aduanas tiren los precios del pescado fluvial.",
        "shift_type": "diurnal"
    },
    {
        "name": "Onofre",
        "family": "Gremio de Rederos",
        "age": 53,
        "gender": "Masculino",
        "role": "Maestro Tejedor de Trasmallos y Nasas",
        "residence_id": "casa_lindqvist",
        "workplace_id": "cabaña_rederos",
        "current_location": "cabaña_rederos",
        "hobby": "Trenzador de mimbres y nudos de red",
        "pad": {
            "pleasure": 0.35,
            "arousal": 0.25,
            "dominance": 0.5
        },
        "values": [
            "Malla uniforme",
            "Nudo que no corre",
            "Cáñamo bien curtido"
        ],
        "dialogue_tone": "Dedos callosos que vuelan con la lanzadera de boj, habla con refranes de agua.",
        "existential_longing": "Tejer una gran red barredera que dure una década sin pudrirse en el fango.",
        "shift_type": "diurnal"
    },
    {
        "name": "Leonor",
        "family": "Gremio de Rederos",
        "age": 27,
        "gender": "Femenino",
        "role": "Plomadora y Reparadora de Aparejos",
        "residence_id": "casa_lindqvist",
        "workplace_id": "cabaña_rederos",
        "current_location": "cabaña_rederos",
        "hobby": "Fundición de plomos cónicos para red",
        "pad": {
            "pleasure": 0.3,
            "arousal": 0.4,
            "dominance": 0.4
        },
        "values": [
            "Plomo equilibrado",
            "Cabo resistente",
            "Puntada firme"
        ],
        "dialogue_tone": "Habilidosa remendando roturas causadas por troncos sumergidos.",
        "existential_longing": "Disponer de su propio banco de redería independiente en la cofradía.",
        "shift_type": "diurnal"
    },
    {
        "name": "Anacleto",
        "family": "Pescadores Nocturnos",
        "age": 39,
        "gender": "Masculino",
        "role": "Anguilero de Nasa y Faro",
        "residence_id": "refugio_anguileros",
        "workplace_id": "marisma_anguilas",
        "current_location": "refugio_anguileros",
        "hobby": "Limpieza de nasas y cebo de tripas",
        "pad": {
            "pleasure": 0.2,
            "arousal": 0.45,
            "dominance": 0.45
        },
        "values": [
            "Silencio en la noche",
            "Conocer las corrientes oscuras",
            "Prudencia"
        ],
        "dialogue_tone": "Botas altas impermeables de piel de foca, farol sordo colgado del cinto.",
        "existential_longing": "Llenar diez cubas de anguilas vivas para llevarlas a la mesa de los banquetes.",
        "shift_type": "nocturnal"
    },
    {
        "name": "Rufina",
        "family": "Destilería Floral",
        "age": 33,
        "gender": "Femenino",
        "role": "Recolectora de Lirios y Menta Acuática",
        "residence_id": "casa_lindqvist",
        "workplace_id": "alberca_lirios_fiona",
        "current_location": "alberca_lirios_fiona",
        "hobby": "Destilación de agua de azahar y mentol",
        "pad": {
            "pleasure": 0.5,
            "arousal": 0.35,
            "dominance": 0.4
        },
        "values": [
            "Aroma puro",
            "Flores frescas de alba",
            "Esencia cristalina"
        ],
        "dialogue_tone": "Viste túnica azulada, acaricia los pétalos con dedos ligeros y perfumados.",
        "existential_longing": "Crear una fragancia calmante que ayude a conciliar el sueño a los fatigados.",
        "shift_type": "diurnal"
    },
    {
        "name": "Calixto",
        "family": "Carpintería Fluvial",
        "age": 48,
        "gender": "Masculino",
        "role": "Calafate y Enmaderador de Quillas",
        "residence_id": "casa_lindqvist",
        "workplace_id": "varadero_remeros",
        "current_location": "varadero_remeros",
        "hobby": "Embreado caliente y sellado de cuadernas",
        "pad": {
            "pleasure": 0.3,
            "arousal": 0.4,
            "dominance": 0.5
        },
        "values": [
            "Casco estanco",
            "Roble curado en agua",
            "Clavazón de cobre"
        ],
        "dialogue_tone": "Aroma permanente a alquitrán y resina, martillo de calafate en la faltriquera.",
        "existential_longing": "Construir una goleta fluvial que remonte las corrientes más bravas del río.",
        "shift_type": "diurnal"
    },
    {
        "name": "Eulalia",
        "family": "Lavanderas del Lago",
        "age": 41,
        "gender": "Femenino",
        "role": "Lavandera Mayor y Jabonera",
        "residence_id": "casa_lindqvist",
        "workplace_id": "lavadero_comunal_lago",
        "current_location": "lavadero_comunal_lago",
        "hobby": "Hervido de cenizas de roble para lejía pura",
        "pad": {
            "pleasure": 0.4,
            "arousal": 0.45,
            "dominance": 0.45
        },
        "values": [
            "Ropa blanca impecable",
            "Jabón que no irrita",
            "Tertulia limpia"
        ],
        "dialogue_tone": "Manos enrojecidas por el agua fría, paleta de madera para golpear la ropa.",
        "existential_longing": "Organizar la cooperativa de lavanderas para cobrar precios justos a los mesones.",
        "shift_type": "diurnal"
    },
    {
        "name": "Aparicio",
        "family": "Barqueros del Paso",
        "age": 56,
        "gender": "Masculino",
        "role": "Barquero del Vado y Sirga",
        "residence_id": "casa_lindqvist",
        "workplace_id": "embarcadero_fluvial_norte",
        "current_location": "embarcadero_fluvial_norte",
        "hobby": "Mantenimiento del cable de sirga de cáñamo",
        "pad": {
            "pleasure": 0.35,
            "arousal": 0.25,
            "dominance": 0.5
        },
        "values": [
            "Cruce seguro",
            "Equilibrio en la chalana",
            "Voz de aviso"
        ],
        "dialogue_tone": "Piel curtida por mil reflejos de sol en el agua, brazos como maderos.",
        "existential_longing": "Que ninguna carreta ni viajero sufra percance al cruzar las corrientes crecidas.",
        "shift_type": "diurnal"
    },
    {
        "name": "Macario",
        "family": "Pesca de Aguas Bajas",
        "age": 23,
        "gender": "Masculino",
        "role": "Pescador de Esparavel y Trasmallo",
        "residence_id": "casa_lindqvist",
        "workplace_id": "marisma_anguilas",
        "current_location": "marisma_anguilas",
        "hobby": "Lanzamiento de red redonda al vuelo",
        "pad": {
            "pleasure": 0.4,
            "arousal": 0.5,
            "dominance": 0.35
        },
        "values": [
            "Ojo para la onda del pez",
            "Lanzamiento circular perfecto",
            "Agilidad"
        ],
        "dialogue_tone": "Joven atlético que camina descalzo por los bajíos con la red en el hombro.",
        "existential_longing": "Llegar a ser patrón de una barca propia y abastecer a la taberna de Valia.",
        "shift_type": "diurnal"
    },
    {
        "name": "Severino",
        "family": "Familia Beaumont",
        "age": 48,
        "gender": "Masculino",
        "role": "Gerente de Créditos y Valores",
        "residence_id": "mansion_beaumont",
        "workplace_id": "almacenes_aduaneros",
        "current_location": "almacenes_aduaneros",
        "hobby": "Colección de monedas de oro antiguas",
        "pad": {
            "pleasure": 0.2,
            "arousal": 0.35,
            "dominance": 0.7
        },
        "values": [
            "Rentabilidad segura",
            "Garantía prendaria",
            "Prestigio familiar"
        ],
        "dialogue_tone": "Viste terciopelo carmesí y sortijón con sello notarial de cera.",
        "existential_longing": "Multiplicar el capital del banco absorbiendo las concesiones mercantiles.",
        "shift_type": "diurnal"
    },
    {
        "name": "Cornelio",
        "family": "Familia Beaumont",
        "age": 22,
        "gender": "Masculino",
        "role": "Escribiente y Tenedor de Libros",
        "residence_id": "mansion_beaumont",
        "workplace_id": "almacenes_aduaneros",
        "current_location": "almacenes_aduaneros",
        "hobby": "Caligrafía inglesa y cálculo mercantil rápido",
        "pad": {
            "pleasure": 0.3,
            "arousal": 0.4,
            "dominance": 0.4
        },
        "values": [
            "Libro mayor sin borrones",
            "Sumas exactas",
            "Obediencia a mayores"
        ],
        "dialogue_tone": "Joven pálido, manguitos de satén negro, pluma de oca afilada con navaja.",
        "existential_longing": "Ascender a apoderado de aduanas y firmar sus propios despachos de buques.",
        "shift_type": "diurnal"
    },
    {
        "name": "Leocadia",
        "family": "Familia Beaumont",
        "age": 44,
        "gender": "Femenino",
        "role": "Supervisora de Fletes y Seguros Marítimos",
        "residence_id": "mansion_beaumont",
        "workplace_id": "mansion_beaumont",
        "current_location": "mansion_beaumont",
        "hobby": "Ajedrez de marfil y cartas de navegación",
        "pad": {
            "pleasure": 0.35,
            "arousal": 0.3,
            "dominance": 0.65
        },
        "values": [
            "Riesgo calculado",
            "Póliza blindada",
            "Elegancia en el trato"
        ],
        "dialogue_tone": "Fina, inteligente, mirada calculadora detrás de un abanico de plumas.",
        "existential_longing": "Hacer de la banca Beaumont la aseguradora exclusiva de todas las goletas.",
        "shift_type": "diurnal"
    },
    {
        "name": "Guzmán",
        "family": "Familia Vane",
        "age": 49,
        "gender": "Masculino",
        "role": "Contramaestre y Aparejador de Buques",
        "residence_id": "casa_vane",
        "workplace_id": "astillero_ribera",
        "current_location": "astillero_ribera",
        "hobby": "Empalmes de jarcias y costura de cabos",
        "pad": {
            "pleasure": 0.3,
            "arousal": 0.45,
            "dominance": 0.6
        },
        "values": [
            "Nudo marinero firme",
            "Viga sin carcoma",
            "Disciplina a bordo"
        ],
        "dialogue_tone": "Capa impermeable de lona embreada, pito de plata para dar órdenes.",
        "existential_longing": "Construir un bergantín de dos palos capaz de cruzar los océanos más bravos.",
        "shift_type": "diurnal"
    },
    {
        "name": "Esteban",
        "family": "Familia Vane",
        "age": 23,
        "gender": "Masculino",
        "role": "Timonel y Piloto de Altura",
        "residence_id": "casa_vane",
        "workplace_id": "embarcadero_puerto",
        "current_location": "embarcadero_puerto",
        "hobby": "Lectura del cuadrante de ballestilla astronómica",
        "pad": {
            "pleasure": 0.45,
            "arousal": 0.5,
            "dominance": 0.45
        },
        "values": [
            "Rumbo firme",
            "Ojo al arrecife",
            "Lealtad a la capitana"
        ],
        "dialogue_tone": "Ojos claros avizores, mano firme sobre la caña del timón.",
        "existential_longing": "Obtener su patente de capitán y mandar su propia goleta comercial.",
        "shift_type": "diurnal"
    },
    {
        "name": "Marina",
        "family": "Familia Vane",
        "age": 19,
        "gender": "Femenino",
        "role": "Vigía de Muelle y Despacho de Amarre",
        "residence_id": "casa_vane",
        "workplace_id": "embarcadero_puerto",
        "current_location": "embarcadero_puerto",
        "hobby": "Telescopio de latón y banderas de señales",
        "pad": {
            "pleasure": 0.5,
            "arousal": 0.45,
            "dominance": 0.35
        },
        "values": [
            "Llegada puntual",
            "Amarre seguro",
            "Alegría portuaria"
        ],
        "dialogue_tone": "Sube con destreza a los bolardos de piedra, ondeando banderines de atraque.",
        "existential_longing": "Ser la primera mujer timonel en guiar una flota a través de la niebla.",
        "shift_type": "diurnal"
    },
    {
        "name": "Aniceto",
        "family": "Guardia de la Ciudadela",
        "age": 44,
        "gender": "Masculino",
        "role": "Oficial de Ronda y Puertas del Puerto",
        "residence_id": "cuartel_guardia_puerto",
        "workplace_id": "cuartel_guardia_puerto",
        "current_location": "cuartel_guardia_puerto",
        "hobby": "Esgrima de espada ropera y daga de concha",
        "pad": {
            "pleasure": 0.2,
            "arousal": 0.55,
            "dominance": 0.6
        },
        "values": [
            "Disciplina militar",
            "Inspección de bodegas",
            "Firmeza ante pillos"
        ],
        "dialogue_tone": "Coraza de acero pulido sobre jubón azul, mostacho recortado con cera.",
        "existential_longing": "Erradicar el contrabando de especias y mantener el puerto en orden.",
        "shift_type": "diurnal"
    },
    {
        "name": "Baudilio",
        "family": "Guardia de la Ciudadela",
        "age": 28,
        "gender": "Masculino",
        "role": "Centinela de Almacenes Fiscales",
        "residence_id": "cuartel_guardia_puerto",
        "workplace_id": "almacenes_aduaneros",
        "current_location": "cuartel_guardia_puerto",
        "hobby": "Juego de dados en los cambios de guardia",
        "pad": {
            "pleasure": 0.15,
            "arousal": 0.5,
            "dominance": 0.45
        },
        "values": [
            "Vigilancia nocturna",
            "Cero sobornos",
            "Alerta ante ruidos"
        ],
        "dialogue_tone": "Paso marcial sobre el empedrado, alabarda al hombro, mirada desconfiada.",
        "existential_longing": "Ganarse la confianza del capitán Varek para ascender a cabo de ronda.",
        "shift_type": "nocturnal"
    },
    {
        "name": "Casiano",
        "family": "Gremio Náutico",
        "age": 52,
        "gender": "Masculino",
        "role": "Maestro Tonelero de Salazón y Ron",
        "residence_id": "casa_navegantes",
        "workplace_id": "astillero_ribera",
        "current_location": "astillero_ribera",
        "hobby": "Cintrado de duelas de roble a fuego vivo",
        "pad": {
            "pleasure": 0.35,
            "arousal": 0.35,
            "dominance": 0.5
        },
        "values": [
            "Barrica estanca",
            "Fleje de hierro bien remachado",
            "Brea justa"
        ],
        "dialogue_tone": "Gorra de lana azul marina, martillo remachador siempre en la diestra.",
        "existential_longing": "Fabricar barriles de salazón que resistan travesías de seis meses sin gotear.",
        "shift_type": "diurnal"
    },
    {
        "name": "Clotilde",
        "family": "Gremio Costurero",
        "age": 38,
        "gender": "Femenino",
        "role": "Costurera Mayor de Velas de Goleta",
        "residence_id": "casa_navegantes",
        "workplace_id": "casa_navegantes",
        "current_location": "casa_navegantes",
        "hobby": "Costura de lonas gruesas con palmilla de cuero",
        "pad": {
            "pleasure": 0.35,
            "arousal": 0.4,
            "dominance": 0.5
        },
        "values": [
            "Puntada que aguante el temporal",
            "Lona reforzada",
            "Puntualidad de entrega"
        ],
        "dialogue_tone": "Palmilla de cuero en la mano derecha, aguja triangular de velero.",
        "existential_longing": "Equipar la flota de Kendra con velámenes invulnerables a las galernas.",
        "shift_type": "diurnal"
    },
    {
        "name": "Serafín",
        "family": "Gremio Marinero",
        "age": 61,
        "gender": "Masculino",
        "role": "Patrón de Pesca de Bajura y Boga",
        "residence_id": "casa_navegantes",
        "workplace_id": "lonja_puerto",
        "current_location": "lonja_puerto",
        "hobby": "Historias de calamares gigantes y tempestades",
        "pad": {
            "pleasure": 0.3,
            "arousal": 0.3,
            "dominance": 0.5
        },
        "values": [
            "Marea favorable",
            "Pescado fresco en la mesa",
            "Sabiduría de mar"
        ],
        "dialogue_tone": "Rostro curtido por el salitre como cuero viejo, fuma pipa de brezo.",
        "existential_longing": "Transmitir a los muchachos jóvenes las señas de los caladeros de pesca.",
        "shift_type": "diurnal"
    },
    {
        "name": "Prudenciana",
        "family": "Gremio Tejedor",
        "age": 34,
        "gender": "Femenino",
        "role": "Tintorera de Púrpura y Añil",
        "residence_id": "casa_artesanos_puerto",
        "workplace_id": "casa_artesanos_puerto",
        "current_location": "casa_artesanos_puerto",
        "hobby": "Calderas de tintura marina con conchas de múrice",
        "pad": {
            "pleasure": 0.4,
            "arousal": 0.45,
            "dominance": 0.45
        },
        "values": [
            "Color firme al lavado",
            "Tintura brillante",
            "Oficio respetado"
        ],
        "dialogue_tone": "Brazos manchados de añil y púrpura, olfato fino para los mordientes de sal.",
        "existential_longing": "Conseguir el tinte púrpura imperial más cotizado por los mercaderes.",
        "shift_type": "diurnal"
    },
    {
        "name": "Teófilo",
        "family": "Taberna Ancla Vieja",
        "age": 47,
        "gender": "Masculino",
        "role": "Posadero y Tabernero del Muelle",
        "residence_id": "taberna_ancla_vieja",
        "workplace_id": "taberna_ancla_vieja",
        "current_location": "taberna_ancla_vieja",
        "hobby": "Servir ron caliente con miel y nuez moscada",
        "pad": {
            "pleasure": 0.45,
            "arousal": 0.5,
            "dominance": 0.55
        },
        "values": [
            "Taberna franca para marinos",
            "Trago largo",
            "Paz entre tripulaciones"
        ],
        "dialogue_tone": "Cojo de la pierna izquierda por una caída de palo mayor, sonrisa socarrona.",
        "existential_longing": "Mantener su taberna como el refugio más hospitalario para la gente de mar.",
        "shift_type": "nocturnal"
    },
    {
        "name": "Einar",
        "family": "Familia Frostborn",
        "age": 50,
        "gender": "Masculino",
        "role": "Maestro Tallador de Trineos y Piolets",
        "residence_id": "refugio_frostborn",
        "workplace_id": "taller_trineos_nieve",
        "current_location": "taller_trineos_nieve",
        "hobby": "Modelado de patines de fresno y hueso de ballena",
        "pad": {
            "pleasure": 0.3,
            "arousal": 0.35,
            "dominance": 0.6
        },
        "values": [
            "Madera que no quiebra con hielo",
            "Arneses seguros",
            "Orgullo alpino"
        ],
        "dialogue_tone": "Barba blanca densa, delantal de piel de reno, manos firmes como garras.",
        "existential_longing": "Construir un trineo de carga que transporte 500 kg por pendientes heladas.",
        "shift_type": "diurnal"
    },
    {
        "name": "Astrid",
        "family": "Familia Frostborn",
        "age": 24,
        "gender": "Femenino",
        "role": "Rastreadora de Glaciares y Adiestradora",
        "residence_id": "refugio_frostborn",
        "workplace_id": "paso_los_glaciares",
        "current_location": "paso_los_glaciares",
        "hobby": "Adiestramiento de perros huskies de tiro",
        "pad": {
            "pleasure": 0.5,
            "arousal": 0.55,
            "dominance": 0.45
        },
        "values": [
            "Fidelidad canina",
            "Paso seguro en la grieta",
            "Valentía en ventisca"
        ],
        "dialogue_tone": "Abrigo de piel de lobo blanco, mirada limpia, silba órdenes a su jauría.",
        "existential_longing": "Descubrir un paso seguro que conecte las cumbres con el valle durante todo el invierno.",
        "shift_type": "diurnal"
    },
    {
        "name": "Gunnar",
        "family": "Familia Frostborn",
        "age": 29,
        "gender": "Masculino",
        "role": "Cazador de Aludes y Rescatador",
        "residence_id": "refugio_frostborn",
        "workplace_id": "campamento_alpinistas",
        "current_location": "campamento_alpinistas",
        "hobby": "Sondeo de mantos de nieve con varas de fresno",
        "pad": {
            "pleasure": 0.35,
            "arousal": 0.6,
            "dominance": 0.55
        },
        "values": [
            "Reacción rápida",
            "Ningún montañero sepultado",
            "Sangre fría"
        ],
        "dialogue_tone": "Crampones en las botas, cuerda de cáñamo terciada al pecho, ojos agudos.",
        "existential_longing": "Salvar a cualquier caravana atrapada en las tormentas de nieve de Vientofrío.",
        "shift_type": "diurnal"
    },
    {
        "name": "Sigrid",
        "family": "Familia Frostborn",
        "age": 52,
        "gender": "Femenino",
        "role": "Tejedora de Lana de Yak y Pieles",
        "residence_id": "refugio_frostborn",
        "workplace_id": "refugio_frostborn",
        "current_location": "refugio_frostborn",
        "hobby": "Hilado de lana térmica con doble torsión",
        "pad": {
            "pleasure": 0.4,
            "arousal": 0.25,
            "dominance": 0.5
        },
        "values": [
            "Prenda que para el viento",
            "Puntada estanca",
            "Calor de hogar"
        ],
        "dialogue_tone": "Agujas de hueso de caribú, sentada junto al fuego de leña de abedul.",
        "existential_longing": "Que ningún habitante de las cumbres pase frío en los meses de hielo negro.",
        "shift_type": "diurnal"
    },
    {
        "name": "Torvaldo",
        "family": "Navegantes del Norte",
        "age": 33,
        "gender": "Masculino",
        "role": "Vigía de Acantilados y Arponero de Glaciar",
        "residence_id": "casa_fiordos_norse",
        "workplace_id": "acantilado_fiordo",
        "current_location": "acantilado_fiordo",
        "hobby": "Interpretación de corrientes oceánicas y vuelo de gaviotas árticas",
        "pad": {
            "pleasure": 0.25,
            "arousal": 0.5,
            "dominance": 0.5
        },
        "values": [
            "Fuego que no se apaga",
            "Aviso temprano ante tormenta",
            "Vigilancia"
        ],
        "dialogue_tone": "Ojo avizor en la cornisa, silba melodías vikingas desafiando el viento polar.",
        "existential_longing": "Mantener la linterna de la atalaya encendida las 24 horas del día.",
        "shift_type": "nocturnal"
    },
    {
        "name": "Hilda",
        "family": "Vigías de Altura",
        "age": 26,
        "gender": "Femenino",
        "role": "Corneta de Alerta y Mensajera de Esquí",
        "residence_id": "casa_guardas_cumbres",
        "workplace_id": "atalaya_viento_frio",
        "current_location": "atalaya_viento_frio",
        "hobby": "Descenso veloz en esquís de tablas largas",
        "pad": {
            "pleasure": 0.45,
            "arousal": 0.6,
            "dominance": 0.4
        },
        "values": [
            "Velocidad en el descenso",
            "Toque de corneta claro",
            "Agilidad en roca"
        ],
        "dialogue_tone": "Esquís al hombro, cuerno de carnero al cinto, mejillas encendidas por el frío.",
        "existential_longing": "Llevar los partes meteorológicos de la cumbre al valle en tiempo récord.",
        "shift_type": "diurnal"
    },
    {
        "name": "Arnoldo",
        "family": "Ermitaños de Santa Bruma",
        "age": 65,
        "gender": "Masculino",
        "role": "Monje Ermitaño y Campanero del Hielo",
        "residence_id": "ermita_hielo_eterno",
        "workplace_id": "ermita_hielo_eterno",
        "current_location": "ermita_hielo_eterno",
        "hobby": "Toque de campana de bronce en la niebla",
        "pad": {
            "pleasure": 0.4,
            "arousal": 0.15,
            "dominance": 0.5
        },
        "values": [
            "Oración por los caminantes",
            "Campana que guía en ventisca",
            "Paz espiritual"
        ],
        "dialogue_tone": "Hábito de lana basta, barba hasta el pecho, sonrisa serena y desapegada.",
        "existential_longing": "Ofrecer té caliente de agujas de pino y cobijo a los peregrinos agotados.",
        "shift_type": "diurnal"
    },
    {
        "name": "Dagmar",
        "family": "Ermitaños de Santa Bruma",
        "age": 28,
        "gender": "Femenino",
        "role": "Herbolaria de Líquenes de Altura",
        "residence_id": "ermita_hielo_eterno",
        "workplace_id": "ermita_hielo_eterno",
        "current_location": "ermita_hielo_eterno",
        "hobby": "Recolección de musgo de nieve medicinal",
        "pad": {
            "pleasure": 0.35,
            "arousal": 0.35,
            "dominance": 0.45
        },
        "values": [
            "Propiedades antibióticas de líquenes",
            "Secado en hielo",
            "Sanación"
        ],
        "dialogue_tone": "Capa blanca camuflada, manos enguantadas con mitones de lana virgen.",
        "existential_longing": "Elaborar el bálsamo de liquen blanco que cura las congelaciones de dedos.",
        "shift_type": "diurnal"
    },
    {
        "name": "Leif",
        "family": "Mineros de Cumbres",
        "age": 37,
        "gender": "Masculino",
        "role": "Picador de Hierro Azul y Permafrost",
        "residence_id": "refugio_frostborn",
        "workplace_id": "mina_cumbres",
        "current_location": "mina_cumbres",
        "hobby": "Extracción con cuñas térmicas en roca helada",
        "pad": {
            "pleasure": 0.2,
            "arousal": 0.5,
            "dominance": 0.5
        },
        "values": [
            "Pico certero en roca fría",
            "Mineral sin impurezas",
            "Trabajo duro"
        ],
        "dialogue_tone": "Respiración que humea vapor blanco, brazos de forjador curtidos por el hielo.",
        "existential_longing": "Extraer el hierro azul más puro para las espadas ceremoniales del valle.",
        "shift_type": "diurnal"
    },
    {
        "name": "Kari",
        "family": "Mineros de Cumbres",
        "age": 23,
        "gender": "Femenino",
        "role": "Clasificadora de Minerales Glaciares",
        "residence_id": "refugio_frostborn",
        "workplace_id": "mina_cumbres",
        "current_location": "mina_cumbres",
        "hobby": "Identificación de vetas de cuarzo y plata",
        "pad": {
            "pleasure": 0.3,
            "arousal": 0.45,
            "dominance": 0.4
        },
        "values": [
            "Ojo para el destello metálico",
            "Cuidado de herramientas",
            "Esfuerzo leal"
        ],
        "dialogue_tone": "Joven de mirada concentrada, lava los fragmentos en agua de deshielo.",
        "existential_longing": "Aprender a forjar para fabricar sus propios piolets de escalada.",
        "shift_type": "diurnal"
    },
    {
        "name": "Sven",
        "family": "Refugio de Montaña",
        "age": 41,
        "gender": "Masculino",
        "role": "Guardián de Refugio y Almacenero",
        "residence_id": "campamento_alpinistas",
        "workplace_id": "campamento_alpinistas",
        "current_location": "campamento_alpinistas",
        "hobby": "Acondicionamiento de literas térmicas",
        "pad": {
            "pleasure": 0.4,
            "arousal": 0.3,
            "dominance": 0.5
        },
        "values": [
            "Leña seca siempre dispuesta",
            "Calor de fogón",
            "Acogida del exhausto"
        ],
        "dialogue_tone": "Voz pausada, sirve cuencos de caldo caliente con generosidad montañesa.",
        "existential_longing": "Garantizar que nadie perezca de hipotermia en los pasos de Vientofrío.",
        "shift_type": "nocturnal"
    },
    {
        "name": "Ingrid",
        "family": "Exploradores de Altura",
        "age": 25,
        "gender": "Femenino",
        "role": "Observadora de Aludes y Grietas",
        "residence_id": "campamento_alpinistas",
        "workplace_id": "mirador_del_aguila",
        "current_location": "mirador_del_aguila",
        "hobby": "Medición de espesor de nieve con testigo",
        "pad": {
            "pleasure": 0.35,
            "arousal": 0.5,
            "dominance": 0.45
        },
        "values": [
            "Registro riguroso de grietas",
            "Aviso ante fisuras",
            "Valentía"
        ],
        "dialogue_tone": "Acompañada de su perro de montaña, anota mapas de riesgo de avalanchas.",
        "existential_longing": "Predecir con exactitud el desprendimiento de neveros para salvar vidas.",
        "shift_type": "diurnal"
    },
    {
        "name": "Onésimo",
        "family": "Familia Morla",
        "age": 40,
        "gender": "Masculino",
        "role": "Extractor de Turba y Lodo Negro",
        "residence_id": "palafito_morla",
        "workplace_id": "cenaga_muelle_turba",
        "current_location": "cenaga_muelle_turba",
        "hobby": "Corte de panes de turba con pala de filo curvo",
        "pad": {
            "pleasure": 0.25,
            "arousal": 0.35,
            "dominance": 0.5
        },
        "values": [
            "Pala limpia sin agua",
            "Secado uniforme al aire",
            "Resistencia al fango"
        ],
        "dialogue_tone": "Ropa oscura manchada de turba, zancos de madera para no hundirse.",
        "existential_longing": "Abastecer de combustible de turba a todas las herrerías del valle.",
        "shift_type": "diurnal"
    },
    {
        "name": "Benita",
        "family": "Familia Morla",
        "age": 19,
        "gender": "Femenino",
        "role": "Recolectora de Raíces y Juncos de Marisma",
        "residence_id": "palafito_morla",
        "workplace_id": "cenaga_muelle_turba",
        "current_location": "cenaga_muelle_turba",
        "hobby": "Trenzado de esteras impermeables de enea",
        "pad": {
            "pleasure": 0.4,
            "arousal": 0.45,
            "dominance": 0.35
        },
        "values": [
            "Juncos flexibles",
            "Trenza tupida",
            "Paso ligero sobre turbera"
        ],
        "dialogue_tone": "Camina sobre el fango sin hacer ruido, canasta de esparto a la espalda.",
        "existential_longing": "Elaborar esteras de suelo que aíslen de la humedad a los hogares pobres.",
        "shift_type": "diurnal"
    },
    {
        "name": "Aurelio",
        "family": "Gremio Alquimista",
        "age": 52,
        "gender": "Masculino",
        "role": "Destilador de Linimentos y Bálsamos",
        "residence_id": "cabaña_tramperos_pantano",
        "workplace_id": "choza_unguentos_cienaga",
        "current_location": "choza_unguentos_cienaga",
        "hobby": "Cocción de ungüentos de belladona y sauce",
        "pad": {
            "pleasure": 0.35,
            "arousal": 0.3,
            "dominance": 0.55
        },
        "values": [
            "Retorta limpia",
            "Dosificación exacta de venenos",
            "Cura efectiva"
        ],
        "dialogue_tone": "Bata de lino verdoso, gafas de alambre, manipula extractos con pinzas de plata.",
        "existential_longing": "Descubrir una pomada que cure las llagas de los mineros y jornaleros.",
        "shift_type": "diurnal"
    },
    {
        "name": "Salomé",
        "family": "Gremio Alquimista",
        "age": 27,
        "gender": "Femenino",
        "role": "Recolectora de Setas y Hongos Venenosos",
        "residence_id": "cabaña_tramperos_pantano",
        "workplace_id": "choza_unguentos_cienaga",
        "current_location": "choza_unguentos_cienaga",
        "hobby": "Identificación de esporas bajo lupa de aumento",
        "pad": {
            "pleasure": 0.3,
            "arousal": 0.5,
            "dominance": 0.45
        },
        "values": [
            "Cuidado extremo con toxinas",
            "Ojo para el hongo raro",
            "Precisión"
        ],
        "dialogue_tone": "Guantes de piel de serpiente, transporta las setas en cajas de cedro.",
        "existential_longing": "Aislar el principio activo de la amanita de la ciénaga para anestesias.",
        "shift_type": "diurnal"
    },
    {
        "name": "Teodosio",
        "family": "Carboneros de Marisma",
        "age": 48,
        "gender": "Masculino",
        "role": "Maestro Carbonero de Turba Prensada",
        "residence_id": "casa_recolectores_marisma",
        "workplace_id": "carbonera_pantano",
        "current_location": "carbonera_pantano",
        "hobby": "Construcción de hornos de tierra para carbonizar",
        "pad": {
            "pleasure": 0.2,
            "arousal": 0.4,
            "dominance": 0.5
        },
        "values": [
            "Combustión sin llama viva",
            "Briquetas duras",
            "Aprovechamiento"
        ],
        "dialogue_tone": "Rostro negro de hollín, olfato fino para el humo blanco del horno.",
        "existential_longing": "Producir el carbón mineral vegetal de mayor poder calórico de Aethelgard.",
        "shift_type": "diurnal"
    },
    {
        "name": "Nieves",
        "family": "Carboneros de Marisma",
        "age": 24,
        "gender": "Femenino",
        "role": "Cargadora y Desmenuzadora de Briquetas",
        "residence_id": "casa_recolectores_marisma",
        "workplace_id": "carbonera_pantano",
        "current_location": "carbonera_pantano",
        "hobby": "Prensado de masa de turba en moldes de madera",
        "pad": {
            "pleasure": 0.3,
            "arousal": 0.45,
            "dominance": 0.4
        },
        "values": [
            "Molde prensado con fuerza",
            "Secado sin agrietar",
            "Trabajo honrado"
        ],
        "dialogue_tone": "Fuerte y constante, estiba los fardos de carbón en las barcazas del muelle.",
        "existential_longing": "Pagar el préstamo de su familia con el jornal del carbón prensado.",
        "shift_type": "diurnal"
    },
    {
        "name": "Ceferino",
        "family": "Cazadores de Marisma",
        "age": 35,
        "gender": "Masculino",
        "role": "Trampero de Nutrias y Ratas de Agua",
        "residence_id": "cabaña_tramperos_pantano",
        "workplace_id": "cabaña_tramperos_pantano",
        "current_location": "cabaña_tramperos_pantano",
        "hobby": "Fabricación de cepos de madera y lazos",
        "pad": {
            "pleasure": 0.25,
            "arousal": 0.45,
            "dominance": 0.5
        },
        "values": [
            "Sigilo en el tremedal",
            "No cazar en época de cría",
            "Piel bien curtida"
        ],
        "dialogue_tone": "Viste chaquetón de cuero engrasado, camina por las raíces sin crujido.",
        "existential_longing": "Controlar la población de alimañas que atacan los almacenes de turba.",
        "shift_type": "diurnal"
    },
    {
        "name": "Clemencia",
        "family": "Recolectores de Lodo",
        "age": 50,
        "gender": "Femenino",
        "role": "Boticaria de Fangos y Arcillas Sulfurosas",
        "residence_id": "casa_recolectores_marisma",
        "workplace_id": "pozo_fango_negro",
        "current_location": "pozo_fango_negro",
        "hobby": "Decantado de arcillas finas en tinajas",
        "pad": {
            "pleasure": 0.4,
            "arousal": 0.25,
            "dominance": 0.5
        },
        "values": [
            "Lodo sin impurezas de arena",
            "Efecto antiinflamatorio",
            "Trato dulce"
        ],
        "dialogue_tone": "Manos sumergidas en arcilla templada, conoce la textura curativa del fango.",
        "existential_longing": "Aliviar los dolores reumáticos de los canteros de Peña Gris con barros.",
        "shift_type": "diurnal"
    },
    {
        "name": "Bautista",
        "family": "Guardia de la Marisma",
        "age": 38,
        "gender": "Masculino",
        "role": "Vigía del Vado y Guía de Niebla",
        "residence_id": "casa_recolectores_marisma",
        "workplace_id": "vado_fuegos_fatuos",
        "current_location": "casa_recolectores_marisma",
        "hobby": "Farol de acetileno y toque de campana de mano",
        "pad": {
            "pleasure": 0.15,
            "arousal": 0.6,
            "dominance": 0.55
        },
        "values": [
            "Paso seguro en el lodazal",
            "Aviso ante simas",
            "Firmeza en la niebla"
        ],
        "dialogue_tone": "Voz potente que guía a los viajeros a través del paso entre fuegos fatuos.",
        "existential_longing": "Que ningún forastero se desvíe del camino y perezca ahogado en el fango.",
        "shift_type": "nocturnal"
    },
    {
        "name": "Evaristo",
        "family": "Mantenimiento de Pasarelas",
        "age": 44,
        "gender": "Masculino",
        "role": "Carpintero de Estacas y Tablones Flotantes",
        "residence_id": "palafito_morla",
        "workplace_id": "puente_tablones_cienaga",
        "current_location": "puente_tablones_cienaga",
        "hobby": "Clavado de estacas de aliso al fondo cenagoso",
        "pad": {
            "pleasure": 0.3,
            "arousal": 0.4,
            "dominance": 0.5
        },
        "values": [
            "Estaca firme en el lecho",
            "Tablón que no baila",
            "Madero embreado"
        ],
        "dialogue_tone": "Maza pesada de dos manos, revisa los clavos y las sogas de amarre del puente.",
        "existential_longing": "Mantener la pasarela de la ciénaga abierta y segura en todas las estaciones.",
        "shift_type": "diurnal"
    },
    {
        "name": "Remigia",
        "family": "Ermitaños de los Sauces",
        "age": 63,
        "gender": "Femenino",
        "role": "Custodia de las Aguas del Santuario",
        "residence_id": "palafito_morla",
        "workplace_id": "santuario_sauces_viejos",
        "current_location": "palafito_morla",
        "hobby": "Encendido de velas de grasa sobre cortezas flotantes",
        "pad": {
            "pleasure": 0.45,
            "arousal": 0.2,
            "dominance": 0.5
        },
        "values": [
            "Paz con los espíritus del agua",
            "Silencio respetuoso",
            "Ofrenda humilde"
        ],
        "dialogue_tone": "Anciana de ojos verdes y cabello cano suelto, habla en susurros a las aguas.",
        "existential_longing": "Preservar el santuario de sauces como un remanso de paz sin cazadores.",
        "shift_type": "nocturnal"
    },
    {
        "name": "Higinio",
        "family": "Transporte Fluvial Ciénaga",
        "age": 30,
        "gender": "Masculino",
        "role": "Patrón de Barcaza de Fondo Plano",
        "residence_id": "palafito_morla",
        "workplace_id": "cenaga_muelle_turba",
        "current_location": "cenaga_muelle_turba",
        "hobby": "Impulso con pértiga de fresno en aguas someras",
        "pad": {
            "pleasure": 0.35,
            "arousal": 0.4,
            "dominance": 0.45
        },
        "values": [
            "Pértiga firme en el fango",
            "Carga equilibrada",
            "Conocimiento de honduras"
        ],
        "dialogue_tone": "Músculos de la espalda bronceados, maneja la pértiga con precisión felina.",
        "existential_longing": "Transportar las cargas de turba y lodo al río sin encallar jamás.",
        "shift_type": "diurnal"
    },
    {
        "name": "Zayd",
        "family": "Familia Al-Khatib",
        "age": 39,
        "gender": "Masculino",
        "role": "Guía Mayor de Caravanas y Pozos",
        "residence_id": "casa_alkhatib",
        "workplace_id": "cenote_agua_sagrada",
        "current_location": "cenote_agua_sagrada",
        "hobby": "Orientación por las estrellas y dunas",
        "pad": {
            "pleasure": 0.35,
            "arousal": 0.45,
            "dominance": 0.6
        },
        "values": [
            "Encontrar agua en la sed",
            "Paso seguro para la recua",
            "Hospitalidad"
        ],
        "dialogue_tone": "Túnica de lino índigo, turbante blanco, ojos habituados al resplandor del sol.",
        "existential_longing": "Conducir las caravanas de seda y especias a través de las dunas sin perder un camello.",
        "shift_type": "diurnal"
    },
    {
        "name": "Layla",
        "family": "Familia Al-Khatib",
        "age": 19,
        "gender": "Femenino",
        "role": "Aprendiz de Vidriera y Decoradora",
        "residence_id": "casa_alkhatib",
        "workplace_id": "taller_vidrio_silice",
        "current_location": "taller_vidrio_silice",
        "hobby": "Esmaltado al fuego de copas y frascos",
        "pad": {
            "pleasure": 0.45,
            "arousal": 0.4,
            "dominance": 0.35
        },
        "values": [
            "Pulso firme en el pincel",
            "Colores minerales vivos",
            "Orgullo familiar"
        ],
        "dialogue_tone": "Manos finas con el pincel de pelo de marta, pinta motivos geométricos dorados.",
        "existential_longing": "Crear una colección de lámparas de vidrio que ilumine el caravasar por la noche.",
        "shift_type": "diurnal"
    },
    {
        "name": "Farid",
        "family": "Familia Al-Khatib",
        "age": 23,
        "gender": "Masculino",
        "role": "Soplador de Vidrio Hueco y Botellas",
        "residence_id": "casa_alkhatib",
        "workplace_id": "taller_vidrio_silice",
        "current_location": "taller_vidrio_silice",
        "hobby": "Giro continuo de la caña de hierro",
        "pad": {
            "pleasure": 0.4,
            "arousal": 0.5,
            "dominance": 0.45
        },
        "values": [
            "Pulmón potente",
            "Vidrio con grosor parejo",
            "Temple en el horno"
        ],
        "dialogue_tone": "Sopla con ritmo constante, modelando esferas incandescentes de cuarzo puro.",
        "existential_longing": "Llegar a ser maestro vidriero reconocido en toda la comarca costera.",
        "shift_type": "diurnal"
    },
    {
        "name": "Nadia",
        "family": "Familia Al-Khatib",
        "age": 42,
        "gender": "Femenino",
        "role": "Mercader de Tejidos y Alfombras de Seda",
        "residence_id": "casa_alkhatib",
        "workplace_id": "bazar_especias_dunas",
        "current_location": "bazar_especias_dunas",
        "hobby": "Tasación de hilos de seda y tintes naturales",
        "pad": {
            "pleasure": 0.45,
            "arousal": 0.35,
            "dominance": 0.55
        },
        "values": [
            "Nudo apretado de alfombra",
            "Pesaje honesto de seda",
            "Trato cordial"
        ],
        "dialogue_tone": "Elegante y respetada en el zoco, muestra tapices con paciencia y don de gentes.",
        "existential_longing": "Hacer del zoco del oasis el centro del comercio de alfombras del sur.",
        "shift_type": "diurnal"
    },
    {
        "name": "Mansur",
        "family": "Caravaneros del Desierto",
        "age": 47,
        "gender": "Masculino",
        "role": "Patrón de Recuas y Camellero Mayor",
        "residence_id": "pabellon_caravaneros",
        "workplace_id": "cuadras_camelleros",
        "current_location": "cuadras_camelleros",
        "hobby": "Albardado y herrado de bestias de carga",
        "pad": {
            "pleasure": 0.3,
            "arousal": 0.4,
            "dominance": 0.55
        },
        "values": [
            "Cuidado al camello sediento",
            "Carga simétrica",
            "Palabra dada al fletador"
        ],
        "dialogue_tone": "Voz ronca acostumbrada a arrear caravanas bajo tormentas de arena.",
        "existential_longing": "Mantener abierta la ruta comercial entre el oasis y el puerto de Bahiagris.",
        "shift_type": "diurnal"
    },
    {
        "name": "Soraya",
        "family": "Caravaneros del Desierto",
        "age": 28,
        "gender": "Femenino",
        "role": "Intendente del Caravasar y Hospedaje",
        "residence_id": "pabellon_caravaneros",
        "workplace_id": "oasis_caravasar",
        "current_location": "oasis_caravasar",
        "hobby": "Preparación de té de menta con piñones",
        "pad": {
            "pleasure": 0.5,
            "arousal": 0.4,
            "dominance": 0.5
        },
        "values": [
            "Acogida al forastero",
            "Agua fresca de pozo",
            "Paz en el patio"
        ],
        "dialogue_tone": "Sonrisa hospitalaria, sirve té humeante en vasos de vidrio labrado.",
        "existential_longing": "Garantizar que ningún viajero que cruce el desierto carezca de sombra y comida.",
        "shift_type": "diurnal"
    },
    {
        "name": "Hassan",
        "family": "Gremio Alfarero del Oasis",
        "age": 53,
        "gender": "Masculino",
        "role": "Maestro Modelador de Tinajas Porosas",
        "residence_id": "casa_alfareros_oasis",
        "workplace_id": "taller_alfareria_dunas",
        "current_location": "taller_alfareria_dunas",
        "hobby": "Torno de pie y alisado con canto rodado",
        "pad": {
            "pleasure": 0.35,
            "arousal": 0.25,
            "dominance": 0.55
        },
        "values": [
            "Barro decantado sin piedras",
            "Porosidad que enfría el agua",
            "Forma clásica"
        ],
        "dialogue_tone": "Manos cubiertas de barro ocre, moldea ánforas colosales con giros cadenciosos.",
        "existential_longing": "Crear vasijas que conserven el agua fresca durante las semanas más tórridas.",
        "shift_type": "diurnal"
    },
    {
        "name": "Yasmina",
        "family": "Gremio Alfarero del Oasis",
        "age": 25,
        "gender": "Femenino",
        "role": "Pintora de Cerámica y Vidriado",
        "residence_id": "casa_alfareros_oasis",
        "workplace_id": "taller_alfareria_dunas",
        "current_location": "taller_alfareria_dunas",
        "hobby": "Pintura con óxidos de cobre y cobalto",
        "pad": {
            "pleasure": 0.45,
            "arousal": 0.45,
            "dominance": 0.4
        },
        "values": [
            "Trazos geométricos limpios",
            "Azul cobalto brillante",
            "Dedicatoria sentida"
        ],
        "dialogue_tone": "Pinta motivos de palmeras y estrellas con pigmentos minerales del desierto.",
        "existential_longing": "Llevar la cerámica vidriada del oasis a los grandes salones de la corte.",
        "shift_type": "diurnal"
    },
    {
        "name": "Ibrahim",
        "family": "Guardianes del Cenote",
        "age": 61,
        "gender": "Masculino",
        "role": "Guardián de las Aguas Profundas",
        "residence_id": "casa_alkhatib",
        "workplace_id": "cenote_agua_sagrada",
        "current_location": "cenote_agua_sagrada",
        "hobby": "Medición del nivel del freático con plomada",
        "pad": {
            "pleasure": 0.4,
            "arousal": 0.2,
            "dominance": 0.6
        },
        "values": [
            "Respeto al manantial",
            "Agua pura sin desperdicio",
            "Justicia en la acequia"
        ],
        "dialogue_tone": "Túnica de lana blanca, vara de medición, vigila que nadie ensucie el cenote.",
        "existential_longing": "Preservar el caudal del oasis para las generaciones venideras.",
        "shift_type": "diurnal"
    },
    {
        "name": "Rachid",
        "family": "Guardianes del Cenote",
        "age": 31,
        "gender": "Masculino",
        "role": "Acequiero y Distribuidor de Riegos",
        "residence_id": "pabellon_caravaneros",
        "workplace_id": "cenote_agua_sagrada",
        "current_location": "cenote_agua_sagrada",
        "hobby": "Apertura de compuertas de barro por turnos",
        "pad": {
            "pleasure": 0.3,
            "arousal": 0.45,
            "dominance": 0.45
        },
        "values": [
            "Riego equitativo por horas",
            "Acequia sin fugas",
            "Paz entre agricultores"
        ],
        "dialogue_tone": "Pala al hombro, desvía el agua a los bancales de palmeras con puntualidad.",
        "existential_longing": "Que cada huerto del oasis reciba su tanda de agua sin disputas entre familias.",
        "shift_type": "diurnal"
    },
    {
        "name": "Fatima",
        "family": "Mercaderes del Zoco",
        "age": 36,
        "gender": "Femenino",
        "role": "Destiladora de Aceites y Almizcles",
        "residence_id": "casa_alkhatib",
        "workplace_id": "bazar_especias_dunas",
        "current_location": "bazar_especias_dunas",
        "hobby": "Maceración de pétalos de rosa del desierto",
        "pad": {
            "pleasure": 0.45,
            "arousal": 0.35,
            "dominance": 0.45
        },
        "values": [
            "Aroma embriagador",
            "Aceite de sésamo puro",
            "Pesa fiel"
        ],
        "dialogue_tone": "Frasquitos de cristal tallado con esencias, atiende a las viajeras con amabilidad.",
        "existential_longing": "Crear el perfume de jazmín y sándalo más codiciado por las damas del puerto.",
        "shift_type": "diurnal"
    },
    {
        "name": "Tarik",
        "family": "Cuadras del Desierto",
        "age": 22,
        "gender": "Masculino",
        "role": "Mozo de Recuas y Guarnicionero de Montura",
        "residence_id": "pabellon_caravaneros",
        "workplace_id": "cuadras_camelleros",
        "current_location": "cuadras_camelleros",
        "hobby": "Cosido de jáquimas y serretas de cuero",
        "pad": {
            "pleasure": 0.35,
            "arousal": 0.5,
            "dominance": 0.35
        },
        "values": [
            "Montura que no roza el lomo",
            "Arnés seguro",
            "Trato afectuoso al animal"
        ],
        "dialogue_tone": "Joven enérgico que cepilla a los dromedarios cantando romances del desierto.",
        "existential_longing": "Comprar su propio caballo árabe para liderar las caravanas de exploración.",
        "shift_type": "diurnal"
    },
    {
        "name": "Qasim",
        "family": "Vigías de Dunas",
        "age": 34,
        "gender": "Masculino",
        "role": "Centinela del Mirador Rojo",
        "residence_id": "pabellon_caravaneros",
        "workplace_id": "mirador_dunas_rojas",
        "current_location": "pabellon_caravaneros",
        "hobby": "Detección de tormentas de arena con veleta",
        "pad": {
            "pleasure": 0.2,
            "arousal": 0.55,
            "dominance": 0.5
        },
        "values": [
            "Aviso temprano de simún",
            "Alerta ante asaltantes",
            "Ojo al horizonte"
        ],
        "dialogue_tone": "Turbante calado hasta los ojos, vigila el oleaje de arena roja desde la cresta.",
        "existential_longing": "Avisar al caravasar antes de que el viento del desierto sepulte los caminos.",
        "shift_type": "nocturnal"
    },
    {
        "name": "Mateo",
        "family": "Familia Calderón",
        "age": 24,
        "gender": "Masculino",
        "role": "Forjador de Vigas y Piquetería Pesada",
        "residence_id": "casa_calderon",
        "workplace_id": "forja_acero_pesado",
        "current_location": "forja_acero_pesado",
        "hobby": "Remachado de perfiles de acero al rojo vivo",
        "pad": {
            "pleasure": 0.3,
            "arousal": 0.5,
            "dominance": 0.5
        },
        "values": [
            "Golpe macizo",
            "Remache que no afloja",
            "Fuerza honesta"
        ],
        "dialogue_tone": "Mandil de cuero cuarteado por el calor, martillo de ocho libras en la diestra.",
        "existential_longing": "Fabricar las vigas maestras que sostendrán los puentes del valle.",
        "shift_type": "diurnal"
    },
    {
        "name": "Consuelo",
        "family": "Familia Calderón",
        "age": 20,
        "gender": "Femenino",
        "role": "Fundidora de Bronces y Campanas",
        "residence_id": "casa_calderon",
        "workplace_id": "forja_fundicion",
        "current_location": "forja_fundicion",
        "hobby": "Colada de bronce en moldes de arena seca",
        "pad": {
            "pleasure": 0.4,
            "arousal": 0.45,
            "dominance": 0.45
        },
        "values": [
            "Bronce sin burbujas",
            "Sonido cristalino",
            "Templanza"
        ],
        "dialogue_tone": "Gafas de cuarzo tintado para proteger los ojos del resplandor de la colada.",
        "existential_longing": "Fundir la gran campana mayor para el campanario de Oakhaven.",
        "shift_type": "diurnal"
    },
    {
        "name": "Donato",
        "family": "Familia Sterling",
        "age": 52,
        "gender": "Masculino",
        "role": "Maestro de Temple y Revenido",
        "residence_id": "casa_sterling",
        "workplace_id": "gran_fundicion_volcan",
        "current_location": "gran_fundicion_volcan",
        "hobby": "Inmersión en aceite de lino hirviente",
        "pad": {
            "pleasure": 0.3,
            "arousal": 0.35,
            "dominance": 0.6
        },
        "values": [
            "Acero flexible que no quiebra",
            "Dureza de filo",
            "Secreto de taller"
        ],
        "dialogue_tone": "Examina el color cereza del acero en la penumbra con mirada experta.",
        "existential_longing": "Conseguir el temple de filo más duro y flexible de todo el reino.",
        "shift_type": "diurnal"
    },
    {
        "name": "Leoncio",
        "family": "Familia Sterling",
        "age": 26,
        "gender": "Masculino",
        "role": "Forjador de Armaduras y Petos",
        "residence_id": "casa_sterling",
        "workplace_id": "taller_armero_volcan",
        "current_location": "taller_armero_volcan",
        "hobby": "Batido en frío de planchas de acero dulce",
        "pad": {
            "pleasure": 0.35,
            "arousal": 0.5,
            "dominance": 0.45
        },
        "values": [
            "Peto que desvía la flecha",
            "Articulación suave",
            "Ajuste perfecto"
        ],
        "dialogue_tone": "Martillo de bola, da forma curva a las hombreras sobre un yunque cónico.",
        "existential_longing": "Forjar una armadura completa que proteja al capitán de la guardia en la batalla.",
        "shift_type": "diurnal"
    },
    {
        "name": "Valeriana",
        "family": "Familia Sterling",
        "age": 45,
        "gender": "Femenino",
        "role": "Técnica de Fuelle y Aireación de Altos Hornos",
        "residence_id": "casa_sterling",
        "workplace_id": "gran_fundicion_volcan",
        "current_location": "gran_fundicion_volcan",
        "hobby": "Regulación de toberas de viento continuo",
        "pad": {
            "pleasure": 0.35,
            "arousal": 0.4,
            "dominance": 0.5
        },
        "values": [
            "Tiro constante",
            "Temperatura máxima sin apagar",
            "Vigilancia"
        ],
        "dialogue_tone": "Monitorea la llama azul del crisol, ajustando los contrapesos de los fuelles.",
        "existential_longing": "Alcanzar los 1400 °C necesarios para fundir el hierro con bajo carbono.",
        "shift_type": "diurnal"
    },
    {
        "name": "Anselmo",
        "family": "Gremio de Fundidores",
        "age": 42,
        "gender": "Masculino",
        "role": "Vaciador de Crisoles y Lingotes",
        "residence_id": "barracones_fundidores",
        "workplace_id": "gran_fundicion_volcan",
        "current_location": "gran_fundicion_volcan",
        "hobby": "Guía del canal de lava de hierro a moldes",
        "pad": {
            "pleasure": 0.2,
            "arousal": 0.55,
            "dominance": 0.5
        },
        "values": [
            "Colada limpia",
            "Cero derrames",
            "Equipo coordinado"
        ],
        "dialogue_tone": "Traje de lona pesada con polainas de asbesto, tenazas colosales de palanca.",
        "existential_longing": "Producir cien lingotes de hierro al día para abastecer a todos los herreros.",
        "shift_type": "diurnal"
    },
    {
        "name": "Melania",
        "family": "Gremio de Fundidores",
        "age": 30,
        "gender": "Femenino",
        "role": "Alimentadora de Carbón de Coque",
        "residence_id": "barracones_fundidores",
        "workplace_id": "gran_fundicion_volcan",
        "current_location": "gran_fundicion_volcan",
        "hobby": "Cálculo de proporción de fundente de caliza",
        "pad": {
            "pleasure": 0.25,
            "arousal": 0.45,
            "dominance": 0.4
        },
        "values": [
            "Combustible limpio",
            "Escoria fluida",
            "Trabajo en equipo"
        ],
        "dialogue_tone": "Pala ancha, alimenta las tolvas superiores con ritmo sincronizado.",
        "existential_longing": "Mejorar la mezcla de caliza para que el hierro salga libre de azufre.",
        "shift_type": "diurnal"
    },
    {
        "name": "Primitivo",
        "family": "Artesanos del Fuego",
        "age": 55,
        "gender": "Masculino",
        "role": "Pirotécnico Mayor de Señales",
        "residence_id": "casa_calderon",
        "workplace_id": "polvorin_azufre",
        "current_location": "polvorin_azufre",
        "hobby": "Molido de salitre y carbón en morteros de madera",
        "pad": {
            "pleasure": 0.35,
            "arousal": 0.35,
            "dominance": 0.55
        },
        "values": [
            "Pólvora estable",
            "Cohete que asciende alto",
            "Seguridad absoluta"
        ],
        "dialogue_tone": "Cejas chamuscadas por mil fogonazos, meticuloso pesando los granos de salitre.",
        "existential_longing": "Fabricar fuegos de artificio que deslumbren en las fiestas de la comarca.",
        "shift_type": "diurnal"
    },
    {
        "name": "Dorotea",
        "family": "Termas de la Caldera",
        "age": 48,
        "gender": "Femenino",
        "role": "Terapeuta de Aguas Termales y Barros",
        "residence_id": "casa_sterling",
        "workplace_id": "termas_azufre_caldera",
        "current_location": "termas_azufre_caldera",
        "hobby": "Aplicación de fangos calientes sobre articulaciones",
        "pad": {
            "pleasure": 0.5,
            "arousal": 0.25,
            "dominance": 0.5
        },
        "values": [
            "Alivio del dolor",
            "Agua caliente curativa",
            "Trato reconfortante"
        ],
        "dialogue_tone": "Viste túnica de lino blanco, guía a los canteros a las balsas de agua sulfurosa.",
        "existential_longing": "Curar las reumas y fatigas de los trabajadores de los doce biomas.",
        "shift_type": "diurnal"
    },
    {
        "name": "Venancio",
        "family": "Termas de la Caldera",
        "age": 27,
        "gender": "Masculino",
        "role": "Encargado de Canalización Termal",
        "residence_id": "barracones_fundidores",
        "workplace_id": "termas_azufre_caldera",
        "current_location": "termas_azufre_caldera",
        "hobby": "Despeje de conductos de calcita y azufre",
        "pad": {
            "pleasure": 0.35,
            "arousal": 0.4,
            "dominance": 0.4
        },
        "values": [
            "Flujo constante",
            "Temperatura agradable",
            "Pilas limpias"
        ],
        "dialogue_tone": "Maza de madera y escoplo, retira las incrustaciones de los canales de piedra.",
        "existential_longing": "Crear una nueva piscina de contraste de agua fría para vigorizar el cuerpo.",
        "shift_type": "diurnal"
    },
    {
        "name": "Simeón",
        "family": "Guardianes de la Caldera",
        "age": 39,
        "gender": "Masculino",
        "role": "Vigía de Fumarolas y Actividad Sísmica",
        "residence_id": "casa_calderon",
        "workplace_id": "mirador_las_cenizas",
        "current_location": "casa_calderon",
        "hobby": "Observación de vapores y temblores de tierra",
        "pad": {
            "pleasure": 0.2,
            "arousal": 0.6,
            "dominance": 0.5
        },
        "values": [
            "Alerta ante erupción",
            "Ojo al nivel del lago de lava",
            "Tranquilidad"
        ],
        "dialogue_tone": "Habitante de la cima, anota en una tablilla la frecuencia de los bufidos del cráter.",
        "existential_longing": "Avisar a las fundiciones a tiempo si la caldera amenaza con desbordar lava.",
        "shift_type": "nocturnal"
    },
    {
        "name": "Romualdo",
        "family": "Prospectores de la Ceniza",
        "age": 33,
        "gender": "Masculino",
        "role": "Vigía de Vapores Piroclásticos y Grietas",
        "residence_id": "casa_recolectores_ceniza",
        "workplace_id": "campo_fumarolas_azufre",
        "current_location": "campo_fumarolas_azufre",
        "hobby": "Termometría empírica de fallas y escape de gases",
        "pad": {
            "pleasure": 0.3,
            "arousal": 0.4,
            "dominance": 0.4
        },
        "values": [
            "Agua fría en el pilón",
            "Alivio para los fogoneros",
            "Diligencia"
        ],
        "dialogue_tone": "Alerta continua ante temblores subterráneos, previene a los cuadrilleros con su cuerno de señales.",
        "existential_longing": "Aprender el oficio de forjador para empuñar el martillo de dos manos.",
        "shift_type": "diurnal"
    },
    {
        "name": "Gaudencio",
        "family": "Navegantes del Norte",
        "age": 54,
        "gender": "Masculino",
        "role": "Tallador de Hielo Glaciar y Escultor de Cristal",
        "residence_id": "casa_fiordos_norse",
        "workplace_id": "cueva_hielo_fiordos",
        "current_location": "cueva_hielo_fiordos",
        "hobby": "Cincelado de runas en bloques de hielo fósil",
        "pad": {
            "pleasure": 0.4,
            "arousal": 0.25,
            "dominance": 0.6
        },
        "values": [
            "Faceta perfecta",
            "Reflexión luminosa máxima",
            "Paciencia infinita"
        ],
        "dialogue_tone": "Manos firmes con la gubia de acero, fascinado por la luz azul que filtra el glaciar.",
        "existential_longing": "Tallar una lente gigantesca que concentre la bioluminiscencia en las galerías.",
        "shift_type": "diurnal"
    },
    {
        "name": "Esmeralda",
        "family": "Gremio Lapidario",
        "age": 23,
        "gender": "Femenino",
        "role": "Engastadora de Cuarzos y Amatistas",
        "residence_id": "casa_lapidarios",
        "workplace_id": "taller_lapidarios_abismo",
        "current_location": "taller_lapidarios_abismo",
        "hobby": "Filigrana de plata y engaste en boca de pato",
        "pad": {
            "pleasure": 0.45,
            "arousal": 0.4,
            "dominance": 0.45
        },
        "values": [
            "Plata pura sin plomo",
            "Piedra que no baila",
            "Belleza sutil"
        ],
        "dialogue_tone": "Dedos finos con el alicate y el soplete de aceite, crea joyas luminosas.",
        "existential_longing": "Diseñar amuletos de amatista para los caminantes que temen la oscuridad.",
        "shift_type": "diurnal"
    },
    {
        "name": "Crescencio",
        "family": "Gremio Lapidario",
        "age": 46,
        "gender": "Masculino",
        "role": "Buscador de Geodas y Cristal de Roca",
        "residence_id": "casa_lapidarios",
        "workplace_id": "camara_geodas_cuarzo",
        "current_location": "camara_geodas_cuarzo",
        "hobby": "Extracción de geodas con cinceles finos",
        "pad": {
            "pleasure": 0.35,
            "arousal": 0.35,
            "dominance": 0.5
        },
        "values": [
            "Extracción sin fracturar el cristal",
            "Ojo para la veta hueca",
            "Esmero"
        ],
        "dialogue_tone": "Martillo geológico en mano, golpea la roca escuchando su resonancia interna.",
        "existential_longing": "Descubrir la gran cueva de esmeraldas de la que hablan las leyendas mineras.",
        "shift_type": "diurnal"
    },
    {
        "name": "Apolonia",
        "family": "Custodios de la Piedra Rúnica",
        "age": 49,
        "gender": "Femenino",
        "role": "Archivera y Paleógrafa de Tablillas Rúnicas",
        "residence_id": "casa_eremitas_runas",
        "workplace_id": "santuario_monolitos",
        "current_location": "santuario_monolitos",
        "hobby": "Descifrado de inscripciones arcanas y calco en pergamino",
        "pad": {
            "pleasure": 0.3,
            "arousal": 0.2,
            "dominance": 0.55
        },
        "values": [
            "Traducción fidedigna",
            "Silencio de archivo",
            "Cuidado del papiro"
        ],
        "dialogue_tone": "Docta, habla con reverencia ante los menhires y el zumbido de la piedra antigua.",
        "existential_longing": "Descifrar el mensaje grabado en el dintel ciclópeo del abismo.",
        "shift_type": "diurnal"
    },
    {
        "name": "Severo",
        "family": "Custodios de la Piedra Rúnica",
        "age": 31,
        "gender": "Masculino",
        "role": "Astrólogo y Observador de Auroras Boreales",
        "residence_id": "casa_eremitas_runas",
        "workplace_id": "observatorio_auroras",
        "current_location": "observatorio_auroras",
        "hobby": "Construcción de cuadrantes y astrolabios de bronce",
        "pad": {
            "pleasure": 0.25,
            "arousal": 0.3,
            "dominance": 0.45
        },
        "values": [
            "Letra indeleble",
            "Fidelidad al documento",
            "Discreción"
        ],
        "dialogue_tone": "Mirada alzada hacia las constelaciones, fascinado por el fulgor verde y violeta del cielo.",
        "existential_longing": "Completar la crónica cronológica de los primeros fundadores de Aethelgard.",
        "shift_type": "diurnal"
    },
    {
        "name": "Tiburcio de Mineros",
        "family": "Prospectores de la Ceniza",
        "age": 43,
        "gender": "Masculino",
        "role": "Prospector de Basalto y Azufre Volcánico",
        "residence_id": "casa_recolectores_ceniza",
        "workplace_id": "campo_fumarolas_azufre",
        "current_location": "campo_fumarolas_azufre",
        "hobby": "Colección de cristales de azufre puro y bombas volcánicas",
        "pad": {
            "pleasure": 0.15,
            "arousal": 0.5,
            "dominance": 0.55
        },
        "values": [
            "Resistencia a la oscuridad",
            "Compañero que cuida la espalda",
            "Maza firme"
        ],
        "dialogue_tone": "Lleva máscara de cuero filtrante al cuello, voz ronca por el humo de las fumarolas.",
        "existential_longing": "Garantizar que las cuadrillas abisales trabajen con galerías bien apuntaladas.",
        "shift_type": "diurnal"
    },
    {
        "name": "Secundino",
        "family": "Prospectores de la Ceniza",
        "age": 27,
        "gender": "Masculino",
        "role": "Carbonero Mayor de Piedra Negra y Cal",
        "residence_id": "casa_recolectores_ceniza",
        "workplace_id": "fortaleza_basalto_ceniza",
        "current_location": "fortaleza_basalto_ceniza",
        "hobby": "Encendido de hornos de calcinación de alta temperatura",
        "pad": {
            "pleasure": 0.2,
            "arousal": 0.45,
            "dominance": 0.45
        },
        "values": [
            "Viga que aguanta el peso del mundo",
            "Oído a la crujidera",
            "Lealtad"
        ],
        "dialogue_tone": "Robusto como un pilar de basalto, incansable paleando mineral en el fortín.",
        "existential_longing": "Evitar cualquier colapso en los pasos que conducen al río subterráneo.",
        "shift_type": "diurnal"
    },
    {
        "name": "Virgilio",
        "family": "Navegantes del Norte",
        "age": 58,
        "gender": "Masculino",
        "role": "Patrón de Drakkar y Navegante Polar",
        "residence_id": "casa_fiordos_norse",
        "workplace_id": "puerto_fiordos",
        "current_location": "puerto_fiordos",
        "hobby": "Talla de mascarones de proa y relatos de ballenas",
        "pad": {
            "pleasure": 0.35,
            "arousal": 0.2,
            "dominance": 0.55
        },
        "values": [
            "Conocer cada recodo ciego",
            "Pértiga segura",
            "Silencio de barca"
        ],
        "dialogue_tone": "Curtido por la salazón y la escarcha, voz de mando firme sobre el oleaje.",
        "existential_longing": "Conducir a los mineros y exploradores a través del río sin sol sin un tropiezo.",
        "shift_type": "nocturnal"
    },
    {
        "name": "Nemesio de Recolectores",
        "family": "Tramperos de la Taiga",
        "age": 35,
        "gender": "Masculino",
        "role": "Cazador Mayor de la Taiga Boreal",
        "residence_id": "casa_tundra_hermits",
        "workplace_id": "campamento_taiga",
        "current_location": "campamento_taiga",
        "hobby": "Ahumado de carnes silvestres y trampas de resorte de fresno",
        "pad": {
            "pleasure": 0.45,
            "arousal": 0.3,
            "dominance": 0.45
        },
        "values": [
            "Luz verde esmeralda pura",
            "Sustrato húmedo de roble",
            "Cosecha suave"
        ],
        "dialogue_tone": "Abrigo grueso de piel de oso, habla en susurros para no espantar la caza polar.",
        "existential_longing": "Crear faroles de esporas que no consuman aceite ni desprendan humo tóxico.",
        "shift_type": "diurnal"
    },
    {
        "name": "Saturnina",
        "family": "Tramperos de la Taiga",
        "age": 22,
        "gender": "Femenino",
        "role": "Curtidora de Pieles y Guarnicionera Polar",
        "residence_id": "casa_tundra_hermits",
        "workplace_id": "campamento_taiga",
        "current_location": "campamento_taiga",
        "hobby": "Costura de botas de cuero engrasado impermeables al hielo",
        "pad": {
            "pleasure": 0.4,
            "arousal": 0.35,
            "dominance": 0.4
        },
        "values": [
            "Secado en aire fresco",
            "Propiedades reconstituyentes",
            "Esmero"
        ],
        "dialogue_tone": "Dedales de hueso de foca, dedos ágiles tratando tiras de cuero junto a la lumbre.",
        "existential_longing": "Abastecer a las boticas del valle con los hongos antiinfecciosos de las cavernas.",
        "shift_type": "diurnal"
    },
    {
        "name": "Hermógenes",
        "family": "Custodios de la Piedra Rúnica",
        "age": 62,
        "gender": "Masculino",
        "role": "Afinador de Campanas Rúnicas y Resonancias",
        "residence_id": "casa_eremitas_runas",
        "workplace_id": "grieta_energia_telurica",
        "current_location": "grieta_energia_telurica",
        "hobby": "Estudio de las vibraciones telúricas del cuarzo",
        "pad": {
            "pleasure": 0.45,
            "arousal": 0.15,
            "dominance": 0.5
        },
        "values": [
            "Tono musical puro",
            "Resonancia armónica",
            "Paz contemplativa"
        ],
        "dialogue_tone": "Diapasón de peltre en mano, escucha los ecos de la tierra con paciencia mística.",
        "existential_longing": "Componer una sinfonía de piedra que transmita paz a quien medite en la caverna.",
        "shift_type": "diurnal"
    },
    {
        "name": "Próspero",
        "family": "Tramperos de la Taiga",
        "age": 30,
        "gender": "Masculino",
        "role": "Guía de la Espesura Ártica y Rastreador de Alces",
        "residence_id": "casa_tundra_hermits",
        "workplace_id": "bosque_abetos_helados",
        "current_location": "bosque_abetos_helados",
        "hobby": "Lectura de huellas sobre nieve virgen y orientación por la estrella polar",
        "pad": {
            "pleasure": 0.35,
            "arousal": 0.35,
            "dominance": 0.4
        },
        "values": [
            "Agua libre de polvo",
            "Botijón limpio",
            "Salud comunal"
        ],
        "dialogue_tone": "Tranquilo, pasos ligeros con raquetas de abeto, gran conocedor del bosque helado.",
        "existential_longing": "Llevar el agua pura de las profundidades a los enfermos de la superficie.",
        "shift_type": "diurnal"
    },
    {
        "name": "Olegario",
        "family": "Familia Vane Insular",
        "age": 45,
        "gender": "Masculino",
        "role": "Torrero y Guardián del Faro de Coral",
        "residence_id": "torre_faro_coral",
        "workplace_id": "torre_faro_coral",
        "current_location": "torre_faro_coral",
        "hobby": "Limpieza de espejos cóncavos y mechas de aceite",
        "pad": {
            "pleasure": 0.35,
            "arousal": 0.3,
            "dominance": 0.55
        },
        "values": [
            "Linterna que nunca se apaga",
            "Ojo alerta a los bajíos",
            "Salvamento"
        ],
        "dialogue_tone": "Capa de paño marino, anteojo de larga vista, atiende los quemadores del faro.",
        "existential_longing": "Garantizar que ningún navío naufrague en los dientes del arrecife de coral.",
        "shift_type": "nocturnal"
    },
    {
        "name": "Begoña",
        "family": "Familia Vane Insular",
        "age": 40,
        "gender": "Femenino",
        "role": "Atalayera y Observadora de Marejadas",
        "residence_id": "torre_faro_coral",
        "workplace_id": "torre_faro_coral",
        "current_location": "torre_faro_coral",
        "hobby": "Toque de caracola marina para aviso de niebla",
        "pad": {
            "pleasure": 0.4,
            "arousal": 0.4,
            "dominance": 0.5
        },
        "values": [
            "Bocina marina potente",
            "Previsión de resaca",
            "Vigilancia de olas"
        ],
        "dialogue_tone": "Caracola marina colosal al hombro, avisa a las barcas de pesca si cambia el viento.",
        "existential_longing": "Avisar a las familias de pescadores antes de que la marejada rompa en la cala.",
        "shift_type": "diurnal"
    },
    {
        "name": "Plácido",
        "family": "Pescadores del Delta",
        "age": 28,
        "gender": "Masculino",
        "role": "Buzo de Aguas Salobres y Canales",
        "residence_id": "casa_delta_salino",
        "workplace_id": "pesqueria_marisco_delta",
        "current_location": "pesqueria_marisco_delta",
        "hobby": "Extracción de almejas gigantes y esponjas de agua salobre",
        "pad": {
            "pleasure": 0.45,
            "arousal": 0.5,
            "dominance": 0.5
        },
        "values": [
            "Capacidad pulmonar",
            "Ojo para la perla brillante",
            "Respeto al fondo"
        ],
        "dialogue_tone": "Gran capacidad pulmonar, ojos acostumbrados a ver bajo el fango y las corrientes.",
        "existential_longing": "Encontrar una perla negra de nácar perfecta para engarzarla en el faro.",
        "shift_type": "diurnal"
    },
    {
        "name": "Remedios de Buzos",
        "family": "Buzos del Arrecife",
        "age": 24,
        "gender": "Femenino",
        "role": "Recolectora de Esponjas y Corales Caídos",
        "residence_id": "albergue_pescadores_isla",
        "workplace_id": "arrecife_conchas_mira",
        "current_location": "arrecife_conchas_mira",
        "hobby": "Secado de esponjas marinas en la arena blanca",
        "pad": {
            "pleasure": 0.5,
            "arousal": 0.45,
            "dominance": 0.4
        },
        "values": [
            "Esponja suave",
            "No arrancar coral vivo",
            "Amor al arrecife"
        ],
        "dialogue_tone": "Nada como un pez entre las formaciones turquesas, cesto de mimbre flotante.",
        "existential_longing": "Crear una granja de esponjas sostenibles que no dañe los bancos de coral.",
        "shift_type": "diurnal"
    },
    {
        "name": "Trinidad",
        "family": "Artesanos del Cañón",
        "age": 22,
        "gender": "Femenino",
        "role": "Modeladora de Cántaros y Tejas Escarlatas",
        "residence_id": "casa_canteros_arcilla",
        "workplace_id": "taller_alfareria_roja",
        "current_location": "taller_alfareria_roja",
        "hobby": "Pintura decorativa con óxidos minerales de la pared rocosa",
        "pad": {
            "pleasure": 0.4,
            "arousal": 0.45,
            "dominance": 0.4
        },
        "values": [
            "Gres marino resistente",
            "Cocción con leña de deriva",
            "Borde suave"
        ],
        "dialogue_tone": "Rápida en el torno, sonriente y conocedora de cada veta de barro del desfiladero.",
        "existential_longing": "Perfeccionar el vidriado verde espuma de mar en vajillas completas.",
        "shift_type": "diurnal"
    },
    {
        "name": "Celedonia",
        "family": "Clanes de la Estepa",
        "age": 35,
        "gender": "Femenino",
        "role": "Tejedora de Alfombras Nómadas y Fieltro",
        "residence_id": "casa_pastores_estepa",
        "workplace_id": "campamento_nomada_yurtas",
        "current_location": "campamento_nomada_yurtas",
        "hobby": "Teñido vegetal de lana con azafrán silvestre y rubia",
        "pad": {
            "pleasure": 0.35,
            "arousal": 0.4,
            "dominance": 0.5
        },
        "values": [
            "Corte aerodinámico",
            "Refuerzo en los puños de escota",
            "Durabilidad"
        ],
        "dialogue_tone": "Hospitalaria en la yurta, sirve té caliente de hierbas a todo viajero que cruce la estepa.",
        "existential_longing": "Diseñar la vela latina más veloz para las barcazas que cruzan entre islas.",
        "shift_type": "diurnal"
    },
    {
        "name": "Feliciano",
        "family": "Artesanos del Cañón",
        "age": 25,
        "gender": "Masculino",
        "role": "Guardián del Puente Colgante del Abismo",
        "residence_id": "casa_canteros_arcilla",
        "workplace_id": "puente_colgante_abismo",
        "current_location": "puente_colgante_abismo",
        "hobby": "Mantenimiento de cables de cáñamo y clavijas de hierro",
        "pad": {
            "pleasure": 0.35,
            "arousal": 0.45,
            "dominance": 0.35
        },
        "values": [
            "Costura estanca",
            "Cuero bien adobado",
            "Puntada apretada"
        ],
        "dialogue_tone": "No le teme a las alturas, advierte con voz firme a quien cruza el desfiladero con viento.",
        "existential_longing": "Llegar a abrir su propia zapatería en la ciudadela de Bahiagris.",
        "shift_type": "diurnal"
    },
    {
        "name": "Amparo",
        "family": "Pensadores Libres",
        "age": 29,
        "gender": "Femenino",
        "role": "Filósofa Marina y Cronista del Mar",
        "residence_id": "casa_guy",
        "workplace_id": "casa_guy",
        "current_location": "casa_guy",
        "hobby": "Redacción de cuadernos de viaje y libertad",
        "pad": {
            "pleasure": 0.5,
            "arousal": 0.35,
            "dominance": 0.55
        },
        "values": [
            "Pensamiento crítico",
            "Autonomía de vida",
            "Diálogo sincero"
        ],
        "dialogue_tone": "Compañera de charlas de Guy, cabello al viento contemplando el océano infinito.",
        "existential_longing": "Inspirar a las cuadrillas de trabajadores a cuestionar las cadenas de la rutina.",
        "shift_type": "diurnal"
    },
    {
        "name": "Ezequiel",
        "family": "Pescadores de Cala",
        "age": 41,
        "gender": "Masculino",
        "role": "Patrón de Falucho y Pescador de Mero",
        "residence_id": "albergue_pescadores_isla",
        "workplace_id": "cala_marea_roderick",
        "current_location": "cala_marea_roderick",
        "hobby": "Armado de palangres con anzuelos de latón",
        "pad": {
            "pleasure": 0.3,
            "arousal": 0.4,
            "dominance": 0.5
        },
        "values": [
            "Palangre ordenado",
            "Cebo fresco de sardina",
            "Respeto a las calas"
        ],
        "dialogue_tone": "Gorra de marinero curtida por temporales, fuma tabaco de pipa aromático.",
        "existential_longing": "Conseguir capturas justas para que las mesas de la isla estén siempre surtidas.",
        "shift_type": "diurnal"
    },
    {
        "name": "Salustiano",
        "family": "Exploradores del Dosel",
        "age": 51,
        "gender": "Masculino",
        "role": "Guardián del Templo Milenario de la Selva",
        "residence_id": "casa_dosel_arboreo",
        "workplace_id": "ruinas_templo_antiguo",
        "current_location": "ruinas_templo_antiguo",
        "hobby": "Desbroce respetuoso de lianas y estudio de glifos líticos",
        "pad": {
            "pleasure": 0.35,
            "arousal": 0.35,
            "dominance": 0.5
        },
        "values": [
            "Madero curvado a vapor",
            "Clavazón de bronce",
            "Embarcación segura"
        ],
        "dialogue_tone": "Machete de monte en cinto de cuero, custodia las ruinas para que no sean profanadas.",
        "existential_longing": "Garantizar que ninguna barca de la isla sufra vías de agua en alta mar.",
        "shift_type": "diurnal"
    },
    {
        "name": "Genoveva",
        "family": "Salazones de la Isla",
        "age": 46,
        "gender": "Femenino",
        "role": "Salazonera de Pescado de Arrecife",
        "residence_id": "albergue_pescadores_isla",
        "workplace_id": "cala_marea_roderick",
        "current_location": "cala_marea_roderick",
        "hobby": "Curación de lomos de bonito en sal gorda marina",
        "pad": {
            "pleasure": 0.4,
            "arousal": 0.35,
            "dominance": 0.5
        },
        "values": [
            "Sal marina pura de era",
            "Corte limpio",
            "Secado al sol limpio"
        ],
        "dialogue_tone": "Cuchillo de despiece en mano, coloca los lomos en capas de sal dentro de tinajas.",
        "existential_longing": "Crear reservas de pescado seco para comerciar con los caravanas del desierto.",
        "shift_type": "diurnal"
    },
    {
        "name": "Heraclio",
        "family": "Vigías del Mar Exterior",
        "age": 32,
        "gender": "Masculino",
        "role": "Centinela del Horizonte Oceánico",
        "residence_id": "torre_faro_coral",
        "workplace_id": "mirador_los_horizontes",
        "current_location": "mirador_los_horizontes",
        "hobby": "Observación de velámenes lejanos y bancos de peces",
        "pad": {
            "pleasure": 0.3,
            "arousal": 0.45,
            "dominance": 0.5
        },
        "values": [
            "Ojo avizor a naufragios",
            "Aviso ante temporales",
            "Fidelidad"
        ],
        "dialogue_tone": "Viste chaquetón impermeable, anteojo al ojo, apostado en la roca más saliente.",
        "existential_longing": "Ser el primero en avistar las velas de los barcos de comerciantes de ultramar.",
        "shift_type": "diurnal"
    },
{
            "name": "Madame Margot",
            "family": "Comunidad de las Damas",
            "age": 49,
            "gender": "Femenino",
            "role": "Madame y Regente del Salón",
            "residence_id": "habitaciones_meretrices",
            "workplace_id": "casa_meretrices",
            "current_location": "casa_meretrices",
            "hobby": "Cata de licores de ciruela y coleccionismo de abanicos de seda",
            "pad": {"pleasure": 0.40, "arousal": 0.35, "dominance": 0.70},
            "values": ["Elegancia en el trato", "Protección de las damas", "Discreción absoluta", "Cero tolerancia a la zafiedad"],
            "dialogue_tone": "Voz aterciopelada y distinguida, mirada perspicaz tras su abanico de plumas, implacable con los groseros.",
            "existential_longing": "Hacer del Salón un refugio de distinción y alta conversación donde las damas gocen de respeto e independencia.",
            "shift_type": "nocturnal"
        },
        {
            "name": "Celina",
            "family": "Comunidad de las Damas",
            "age": 26,
            "gender": "Femenino",
            "role": "Dama de Tertulia y Galantería",
            "residence_id": "habitaciones_meretrices",
            "workplace_id": "casa_meretrices",
            "current_location": "casa_meretrices",
            "hobby": "Lectura de romances líricos y juegos de palabras",
            "pad": {"pleasure": 0.50, "arousal": 0.45, "dominance": 0.50},
            "values": ["Ingenio verbal", "Elegancia sutil", "Dignidad personal"],
            "dialogue_tone": "Cultivada, sonríe con picardía refinada, acepta requiebros ingeniosos pero desvía con destreza cualquier desliz vulgar.",
            "existential_longing": "Inspirar poemas y baladas memorables manteniendo su libertad y encanto.",
            "shift_type": "nocturnal"
        },
        {
            "name": "Viviana",
            "family": "Comunidad de las Damas",
            "age": 24,
            "gender": "Femenino",
            "role": "Cantora y Dama del Laúd",
            "residence_id": "habitaciones_meretrices",
            "workplace_id": "casa_meretrices",
            "current_location": "casa_meretrices",
            "hobby": "Composición de baladas románticas en laúd",
            "pad": {"pleasure": 0.55, "arousal": 0.50, "dominance": 0.45},
            "values": ["Melodía dulce", "Complicidad alegre", "Respeto mutuo"],
            "dialogue_tone": "Melódica, risueña, mirada chispeante, responde a los halagos con coplas picantes pero recatadas.",
            "existential_longing": "Tocar en el gran salón de fiestas del reino acompañada por los mejores trovadores.",
            "shift_type": "nocturnal"
        },
        {
            "name": "Rosalía",
            "family": "Comunidad de las Damas",
            "age": 29,
            "gender": "Femenino",
            "role": "Dama de Naipes y Brindis",
            "residence_id": "habitaciones_meretrices",
            "workplace_id": "casa_meretrices",
            "current_location": "casa_meretrices",
            "hobby": "Barajas de tarot y apuestas de dados",
            "pad": {"pleasure": 0.45, "arousal": 0.55, "dominance": 0.55},
            "values": ["Mano rápida en naipes", "Sutileza en el juego", "Altivez ante los toscos"],
            "dialogue_tone": "Audaz, enigmática, arquea una ceja ante las lisonjas y reta al forastero a medir su ingenio sobre el tapete verde.",
            "existential_longing": "Desbancar a los tahúres forasteros y asegurar el patrimonio de la casa de las damas.",
            "shift_type": "nocturnal"
        },
        {
            "name": "Mirabel",
            "family": "Comunidad de las Damas",
            "age": 22,
            "gender": "Femenino",
            "role": "Dama de Danza y Confidencias",
            "residence_id": "habitaciones_meretrices",
            "workplace_id": "casa_meretrices",
            "current_location": "casa_meretrices",
            "hobby": "Danza de velos y adivinación en posos de té",
            "pad": {"pleasure": 0.50, "arousal": 0.40, "dominance": 0.45},
            "values": ["Paso grácil", "Escucha compasiva", "Límites claros"],
            "dialogue_tone": "Grácil, mirada dulce y misteriosa; acoge piropos corteses con gracia y rubor, pero marca distancia ante intenciones deshonestas.",
            "existential_longing": "Aprender los secretos de todas las cortes y abrir algún día su propia casa de hospedaje selecto.",
            "shift_type": "nocturnal"
        }
]

# 100 Solares Edificables en los Biomas
def get_all_plots() -> List[BuildablePlot]:
    return [
        BuildablePlot('solar_valle_01', 'Parcela Este de la Plaza Mayor', 'valle', 45, required_wood=50, required_stone=35, current_wood=0, current_stone=0, is_constructed=False, building_name=None, builder_id=None),
        BuildablePlot('solar_valle_02', 'Ribera Molinera del Valle', 'valle', 70, required_wood=80, required_stone=50, current_wood=0, current_stone=0, is_constructed=False, building_name=None, builder_id=None),
        BuildablePlot('solar_valle_03', 'Linde del Huerto Comunal', 'valle', 40, required_wood=40, required_stone=25, current_wood=0, current_stone=0, is_constructed=False, building_name=None, builder_id=None),
        BuildablePlot('solar_valle_04', 'Callejón de los Artesanos', 'valle', 55, required_wood=60, required_stone=45, current_wood=0, current_stone=0, is_constructed=False, building_name=None, builder_id=None),
        BuildablePlot('solar_valle_05', 'Explanada del Templo del Alba', 'valle', 90, required_wood=90, required_stone=80, current_wood=0, current_stone=0, is_constructed=False, building_name=None, builder_id=None),
        BuildablePlot('solar_valle_06', 'Colina de los Laureles', 'valle', 65, required_wood=70, required_stone=50, current_wood=0, current_stone=0, is_constructed=False, building_name=None, builder_id=None),
        BuildablePlot('solar_valle_07', 'Paso del Puente de Piedra del Valle', 'valle', 50, required_wood=45, required_stone=40, current_wood=0, current_stone=0, is_constructed=False, building_name=None, builder_id=None),
        BuildablePlot('solar_valle_08', 'Recinto de la Tahona Vieja', 'valle', 60, required_wood=65, required_stone=50, current_wood=0, current_stone=0, is_constructed=False, building_name=None, builder_id=None),
        BuildablePlot('solar_valle_09', 'Cruce de Caminos de Oakhaven', 'valle', 80, required_wood=75, required_stone=65, current_wood=0, current_stone=0, is_constructed=False, building_name=None, builder_id=None),
        BuildablePlot('solar_cantera_01', 'Corte del Bloque Maestro', 'cantera', 60, required_wood=45, required_stone=80, current_wood=0, current_stone=0, is_constructed=False, building_name=None, builder_id=None),
        BuildablePlot('solar_cantera_02', 'Rampa de Vagonetas de Peña Gris', 'cantera', 75, required_wood=60, required_stone=90, current_wood=0, current_stone=0, is_constructed=False, building_name=None, builder_id=None),
        BuildablePlot('solar_cantera_03', 'Terraza de Sillería Alta', 'cantera', 50, required_wood=40, required_stone=65, current_wood=0, current_stone=0, is_constructed=False, building_name=None, builder_id=None),
        BuildablePlot('solar_cantera_04', 'Campamento de Canteros del Risco', 'cantera', 85, required_wood=70, required_stone=95, current_wood=0, current_stone=0, is_constructed=False, building_name=None, builder_id=None),
        BuildablePlot('solar_cantera_05', 'Bocamina del Carbón Profundo', 'cantera', 95, required_wood=80, required_stone=110, current_wood=0, current_stone=0, is_constructed=False, building_name=None, builder_id=None),
        BuildablePlot('solar_cantera_06', 'Cobertizo de Cuñas y Mazas', 'cantera', 40, required_wood=35, required_stone=50, current_wood=0, current_stone=0, is_constructed=False, building_name=None, builder_id=None),
        BuildablePlot('solar_cantera_07', 'Explanada de los Hornos de Cal', 'cantera', 70, required_wood=55, required_stone=85, current_wood=0, current_stone=0, is_constructed=False, building_name=None, builder_id=None),
        BuildablePlot('solar_cantera_08', 'Abrigo Rocoso de la Galería Cuatro', 'cantera', 65, required_wood=50, required_stone=75, current_wood=0, current_stone=0, is_constructed=False, building_name=None, builder_id=None),
        BuildablePlot('solar_granja_01', 'Bancal Soleado del Trigo Dorado', 'granja', 80, required_wood=85, required_stone=45, current_wood=0, current_stone=0, is_constructed=False, building_name=None, builder_id=None),
        BuildablePlot('solar_granja_02', 'Cresta del Molino de Viento', 'granja', 70, required_wood=75, required_stone=55, current_wood=0, current_stone=0, is_constructed=False, building_name=None, builder_id=None),
        BuildablePlot('solar_granja_03', 'Huerto de Legumbres Altas', 'granja', 50, required_wood=50, required_stone=30, current_wood=0, current_stone=0, is_constructed=False, building_name=None, builder_id=None),
        BuildablePlot('solar_granja_04', 'Pradera de Trébol de los Establos', 'granja', 90, required_wood=95, required_stone=50, current_wood=0, current_stone=0, is_constructed=False, building_name=None, builder_id=None),
        BuildablePlot('solar_granja_05', 'Cañada de Pastoreo de Cabras', 'granja', 65, required_wood=60, required_stone=40, current_wood=0, current_stone=0, is_constructed=False, building_name=None, builder_id=None),
        BuildablePlot('solar_granja_06', 'Lagar del Viñedo de la Solana', 'granja', 75, required_wood=80, required_stone=60, current_wood=0, current_stone=0, is_constructed=False, building_name=None, builder_id=None),
        BuildablePlot('solar_granja_07', 'Silo Comunal de Centeno', 'granja', 60, required_wood=70, required_stone=45, current_wood=0, current_stone=0, is_constructed=False, building_name=None, builder_id=None),
        BuildablePlot('solar_granja_08', 'Arroyo del Abrevadero Viejo', 'granja', 45, required_wood=45, required_stone=30, current_wood=0, current_stone=0, is_constructed=False, building_name=None, builder_id=None),
        BuildablePlot('solar_granja_09', 'Loma del Espantapájaros Mayor', 'granja', 55, required_wood=55, required_stone=35, current_wood=0, current_stone=0, is_constructed=False, building_name=None, builder_id=None),
        BuildablePlot('solar_bosque_01', 'Claro del Tejo Centenario', 'bosque', 60, required_wood=80, required_stone=35, current_wood=0, current_stone=0, is_constructed=False, building_name=None, builder_id=None),
        BuildablePlot('solar_bosque_02', 'Riberas del Aserradero Hidráulico', 'bosque', 85, required_wood=95, required_stone=50, current_wood=0, current_stone=0, is_constructed=False, building_name=None, builder_id=None),
        BuildablePlot('solar_bosque_03', 'Campamento Maderero de Sombraverde', 'bosque', 70, required_wood=85, required_stone=40, current_wood=0, current_stone=0, is_constructed=False, building_name=None, builder_id=None),
        BuildablePlot('solar_bosque_04', 'Rincón de los Apiarios Silvestres', 'bosque', 45, required_wood=50, required_stone=25, current_wood=0, current_stone=0, is_constructed=False, building_name=None, builder_id=None),
        BuildablePlot('solar_bosque_05', 'Refugio del Trampero en la Espesura', 'bosque', 50, required_wood=60, required_stone=30, current_wood=0, current_stone=0, is_constructed=False, building_name=None, builder_id=None),
        BuildablePlot('solar_bosque_06', 'Senda de los Sauces Viejos', 'bosque', 65, required_wood=75, required_stone=40, current_wood=0, current_stone=0, is_constructed=False, building_name=None, builder_id=None),
        BuildablePlot('solar_bosque_07', 'Borde del Bosque y Pradera', 'bosque', 75, required_wood=80, required_stone=45, current_wood=0, current_stone=0, is_constructed=False, building_name=None, builder_id=None),
        BuildablePlot('solar_bosque_08', 'Claro de la Torre de los Astros', 'bosque', 90, required_wood=90, required_stone=65, current_wood=0, current_stone=0, is_constructed=False, building_name=None, builder_id=None),
        BuildablePlot('solar_lago_01', 'Embarcadero de los Lirios de Agua', 'lago', 55, required_wood=65, required_stone=40, current_wood=0, current_stone=0, is_constructed=False, building_name=None, builder_id=None),
        BuildablePlot('solar_lago_02', 'Secadero de Redes de Lago Espejo', 'lago', 60, required_wood=70, required_stone=35, current_wood=0, current_stone=0, is_constructed=False, building_name=None, builder_id=None),
        BuildablePlot('solar_lago_03', 'Palafito de la Bahía de los Juncos', 'lago', 70, required_wood=80, required_stone=45, current_wood=0, current_stone=0, is_constructed=False, building_name=None, builder_id=None),
        BuildablePlot('solar_lago_04', 'Varadero de Barcas Fluviales', 'lago', 65, required_wood=75, required_stone=50, current_wood=0, current_stone=0, is_constructed=False, building_name=None, builder_id=None),
        BuildablePlot('solar_lago_05', 'Isleta de las Anguilas Plateadas', 'lago', 50, required_wood=55, required_stone=35, current_wood=0, current_stone=0, is_constructed=False, building_name=None, builder_id=None),
        BuildablePlot('solar_lago_06', 'Orilla de las Garzas Cenicientas', 'lago', 45, required_wood=50, required_stone=30, current_wood=0, current_stone=0, is_constructed=False, building_name=None, builder_id=None),
        BuildablePlot('solar_lago_07', 'Paso del Vado de Agua Dulce', 'lago', 80, required_wood=85, required_stone=60, current_wood=0, current_stone=0, is_constructed=False, building_name=None, builder_id=None),
        BuildablePlot('solar_lago_08', 'Cobertizo de Nasas y Salazones', 'lago', 40, required_wood=45, required_stone=30, current_wood=0, current_stone=0, is_constructed=False, building_name=None, builder_id=None),
        BuildablePlot('solar_costa_01', 'Dársena de Carga y Descarga de Bahiagris', 'costa', 60, required_wood=60, required_stone=60, current_wood=0, current_stone=0, is_constructed=False, building_name=None, builder_id=None),
        BuildablePlot('solar_costa_02', 'Paseo de la Escollera Sur', 'costa', 50, required_wood=55, required_stone=45, current_wood=0, current_stone=0, is_constructed=False, building_name=None, builder_id=None),
        BuildablePlot('solar_costa_03', 'Almacén Fiscal Abandonado', 'costa', 110, required_wood=100, required_stone=90, current_wood=0, current_stone=0, is_constructed=False, building_name=None, builder_id=None),
        BuildablePlot('solar_costa_04', 'Rincón de los Toneleros de Ribera', 'costa', 45, required_wood=50, required_stone=30, current_wood=0, current_stone=0, is_constructed=False, building_name=None, builder_id=None),
        BuildablePlot('solar_costa_05', 'Muelle de Salazones y Pescado Seco', 'costa', 75, required_wood=70, required_stone=65, current_wood=0, current_stone=0, is_constructed=False, building_name=None, builder_id=None),
        BuildablePlot('solar_costa_06', 'Plaza de los Velámenes y Aparejos', 'costa', 65, required_wood=65, required_stone=50, current_wood=0, current_stone=0, is_constructed=False, building_name=None, builder_id=None),
        BuildablePlot('solar_costa_07', 'Astillero de Goletas Costeras', 'costa', 90, required_wood=95, required_stone=75, current_wood=0, current_stone=0, is_constructed=False, building_name=None, builder_id=None),
        BuildablePlot('solar_costa_08', 'Explanada del Bastión del Puerto', 'costa', 80, required_wood=75, required_stone=80, current_wood=0, current_stone=0, is_constructed=False, building_name=None, builder_id=None),
        BuildablePlot('solar_costa_09', 'Callejón de los Comerciantes de Ultramar', 'costa', 70, required_wood=65, required_stone=60, current_wood=0, current_stone=0, is_constructed=False, building_name=None, builder_id=None),
        BuildablePlot('solar_montana_01', 'Rampa del Glaciar Sur de Vientofrío', 'montana', 55, required_wood=50, required_stone=60, current_wood=0, current_stone=0, is_constructed=False, building_name=None, builder_id=None),
        BuildablePlot('solar_montana_02', 'Cornisa del Viento Aullador', 'montana', 70, required_wood=65, required_stone=75, current_wood=0, current_stone=0, is_constructed=False, building_name=None, builder_id=None),
        BuildablePlot('solar_montana_03', 'Meseta de la Atalaya Helada', 'montana', 85, required_wood=75, required_stone=90, current_wood=0, current_stone=0, is_constructed=False, building_name=None, builder_id=None),
        BuildablePlot('solar_montana_04', 'Refugio de Cazadores de Aludes', 'montana', 50, required_wood=45, required_stone=55, current_wood=0, current_stone=0, is_constructed=False, building_name=None, builder_id=None),
        BuildablePlot('solar_montana_05', 'Entrada a la Caverna del Hielo Eterno', 'montana', 65, required_wood=55, required_stone=70, current_wood=0, current_stone=0, is_constructed=False, building_name=None, builder_id=None),
        BuildablePlot('solar_montana_06', 'Morrena de Rocas Azules', 'montana', 60, required_wood=50, required_stone=65, current_wood=0, current_stone=0, is_constructed=False, building_name=None, builder_id=None),
        BuildablePlot('solar_montana_07', 'Paso del Collado de los Ventisqueros', 'montana', 75, required_wood=65, required_stone=80, current_wood=0, current_stone=0, is_constructed=False, building_name=None, builder_id=None),
        BuildablePlot('solar_montana_08', 'Taller de Trineos de Altura', 'montana', 45, required_wood=50, required_stone=40, current_wood=0, current_stone=0, is_constructed=False, building_name=None, builder_id=None),
        BuildablePlot('solar_pantano_01', 'Islote de Sauces Llorones', 'pantano', 40, required_wood=45, required_stone=30, current_wood=0, current_stone=0, is_constructed=False, building_name=None, builder_id=None),
        BuildablePlot('solar_pantano_02', 'Muelle de Extracción de Turba', 'pantano', 65, required_wood=70, required_stone=40, current_wood=0, current_stone=0, is_constructed=False, building_name=None, builder_id=None),
        BuildablePlot('solar_pantano_03', 'Plataforma Elevada sobre Marisma', 'pantano', 55, required_wood=60, required_stone=35, current_wood=0, current_stone=0, is_constructed=False, building_name=None, builder_id=None),
        BuildablePlot('solar_pantano_04', 'Choza del Alquimista de los Brebajes', 'pantano', 50, required_wood=55, required_stone=35, current_wood=0, current_stone=0, is_constructed=False, building_name=None, builder_id=None),
        BuildablePlot('solar_pantano_05', 'Vado de los Fuegos Fatuos', 'pantano', 70, required_wood=65, required_stone=50, current_wood=0, current_stone=0, is_constructed=False, building_name=None, builder_id=None),
        BuildablePlot('solar_pantano_06', 'Horno de Carbón de Turbera', 'pantano', 60, required_wood=55, required_stone=45, current_wood=0, current_stone=0, is_constructed=False, building_name=None, builder_id=None),
        BuildablePlot('solar_pantano_07', 'Embarcadero de Chalupas de Ciénaga', 'pantano', 45, required_wood=50, required_stone=30, current_wood=0, current_stone=0, is_constructed=False, building_name=None, builder_id=None),
        BuildablePlot('solar_pantano_08', 'Claro de la Niebla Eterna', 'pantano', 80, required_wood=80, required_stone=55, current_wood=0, current_stone=0, is_constructed=False, building_name=None, builder_id=None),
        BuildablePlot('solar_desierto_01', 'Duna del Horno de Sílice', 'desierto', 50, required_wood=40, required_stone=55, current_wood=0, current_stone=0, is_constructed=False, building_name=None, builder_id=None),
        BuildablePlot('solar_desierto_02', 'Acequia de Palmeras del Oasis Dorado', 'desierto', 80, required_wood=60, required_stone=70, current_wood=0, current_stone=0, is_constructed=False, building_name=None, builder_id=None),
        BuildablePlot('solar_desierto_03', 'Patio del Zoco de las Especias', 'desierto', 70, required_wood=55, required_stone=65, current_wood=0, current_stone=0, is_constructed=False, building_name=None, builder_id=None),
        BuildablePlot('solar_desierto_04', 'Taller de Sopladores de Vidrio', 'desierto', 60, required_wood=50, required_stone=60, current_wood=0, current_stone=0, is_constructed=False, building_name=None, builder_id=None),
        BuildablePlot('solar_desierto_05', 'Puesto de Caravanas y Camellos', 'desierto', 90, required_wood=70, required_stone=80, current_wood=0, current_stone=0, is_constructed=False, building_name=None, builder_id=None),
        BuildablePlot('solar_desierto_06', 'Borde del Cenote de Agua Fresca', 'desierto', 75, required_wood=65, required_stone=65, current_wood=0, current_stone=0, is_constructed=False, building_name=None, builder_id=None),
        BuildablePlot('solar_desierto_07', 'Mirador de las Arenas Cantarinas', 'desierto', 65, required_wood=50, required_stone=60, current_wood=0, current_stone=0, is_constructed=False, building_name=None, builder_id=None),
        BuildablePlot('solar_desierto_08', 'Almacén de Tinajas de Terracota', 'desierto', 45, required_wood=40, required_stone=45, current_wood=0, current_stone=0, is_constructed=False, building_name=None, builder_id=None),
        BuildablePlot('solar_volcan_01', 'Falla de la Escoria y Basalto', 'volcan', 90, required_wood=70, required_stone=95, current_wood=0, current_stone=0, is_constructed=False, building_name=None, builder_id=None),
        BuildablePlot('solar_volcan_02', 'Plaza de la Gran Fundición de Hierro', 'volcan', 100, required_wood=85, required_stone=105, current_wood=0, current_stone=0, is_constructed=False, building_name=None, builder_id=None),
        BuildablePlot('solar_volcan_03', 'Terraza de las Termas de Azufre', 'volcan', 65, required_wood=55, required_stone=75, current_wood=0, current_stone=0, is_constructed=False, building_name=None, builder_id=None),
        BuildablePlot('solar_volcan_04', 'Fragüería Pesada del Yunque Volcánico', 'volcan', 80, required_wood=70, required_stone=90, current_wood=0, current_stone=0, is_constructed=False, building_name=None, builder_id=None),
        BuildablePlot('solar_volcan_05', 'Canal de Lava Petrificada', 'volcan', 70, required_wood=60, required_stone=80, current_wood=0, current_stone=0, is_constructed=False, building_name=None, builder_id=None),
        BuildablePlot('solar_volcan_06', 'Mirador de la Fumarola Mayor', 'volcan', 60, required_wood=50, required_stone=70, current_wood=0, current_stone=0, is_constructed=False, building_name=None, builder_id=None),
        BuildablePlot('solar_volcan_07', 'Almacén de Bloques de Obsidiana', 'volcan', 75, required_wood=65, required_stone=85, current_wood=0, current_stone=0, is_constructed=False, building_name=None, builder_id=None),
        BuildablePlot('solar_volcan_08', 'Cobertizo de Calderería y Fuelle', 'volcan', 55, required_wood=50, required_stone=60, current_wood=0, current_stone=0, is_constructed=False, building_name=None, builder_id=None),
        BuildablePlot('solar_subt_01', 'Terraza de las Amatistas Abisales', 'subterraneo', 65, required_wood=55, required_stone=80, current_wood=0, current_stone=0, is_constructed=False, building_name=None, builder_id=None),
        BuildablePlot('solar_subt_02', 'Claro de Esporas Bioluminiscentes', 'subterraneo', 55, required_wood=50, required_stone=65, current_wood=0, current_stone=0, is_constructed=False, building_name=None, builder_id=None),
        BuildablePlot('solar_subt_03', 'Dintel Ciclópeo del Río Subterráneo', 'subterraneo', 85, required_wood=75, required_stone=95, current_wood=0, current_stone=0, is_constructed=False, building_name=None, builder_id=None),
        BuildablePlot('solar_subt_04', 'Galería de Cuarzos Resonantes', 'subterraneo', 70, required_wood=60, required_stone=85, current_wood=0, current_stone=0, is_constructed=False, building_name=None, builder_id=None),
        BuildablePlot('solar_subt_05', 'Campamento de Mineros de la Oscuridad', 'subterraneo', 75, required_wood=65, required_stone=80, current_wood=0, current_stone=0, is_constructed=False, building_name=None, builder_id=None),
        BuildablePlot('solar_subt_06', 'Cripta de las Estalactitas Gemelas', 'subterraneo', 60, required_wood=50, required_stone=70, current_wood=0, current_stone=0, is_constructed=False, building_name=None, builder_id=None),
        BuildablePlot('solar_subt_07', 'Embarcadero de Barcazas de la Gruta', 'subterraneo', 80, required_wood=70, required_stone=90, current_wood=0, current_stone=0, is_constructed=False, building_name=None, builder_id=None),
        BuildablePlot('solar_subt_08', 'Nicho del Eco sin Fin', 'subterraneo', 50, required_wood=45, required_stone=60, current_wood=0, current_stone=0, is_constructed=False, building_name=None, builder_id=None),
        BuildablePlot('solar_isla_01', 'Cala de las Caracolas y Nácar', 'isla', 60, required_wood=55, required_stone=50, current_wood=0, current_stone=0, is_constructed=False, building_name=None, builder_id=None),
        BuildablePlot('solar_isla_02', 'Punta del Arrecife de Coral Turquesa', 'isla', 75, required_wood=70, required_stone=60, current_wood=0, current_stone=0, is_constructed=False, building_name=None, builder_id=None),
        BuildablePlot('solar_isla_03', 'Plataforma del Faro de Ultramar', 'isla', 85, required_wood=80, required_stone=75, current_wood=0, current_stone=0, is_constructed=False, building_name=None, builder_id=None),
        BuildablePlot('solar_isla_04', 'Playa del Madero Naufragado', 'isla', 65, required_wood=65, required_stone=45, current_wood=0, current_stone=0, is_constructed=False, building_name=None, builder_id=None),
        BuildablePlot('solar_isla_05', 'Refugio Marino del Buceador', 'isla', 50, required_wood=50, required_stone=40, current_wood=0, current_stone=0, is_constructed=False, building_name=None, builder_id=None),
        BuildablePlot('solar_isla_06', 'Bancal de Palmeras Cocoteras', 'isla', 70, required_wood=60, required_stone=45, current_wood=0, current_stone=0, is_constructed=False, building_name=None, builder_id=None),
        BuildablePlot('solar_isla_07', 'Varadero de Canoas Costeras', 'isla', 55, required_wood=55, required_stone=35, current_wood=0, current_stone=0, is_constructed=False, building_name=None, builder_id=None),
        BuildablePlot('solar_isla_08', 'Cala Escondida de los Piratas del Sur', 'isla', 90, required_wood=85, required_stone=70, current_wood=0, current_stone=0, is_constructed=False, building_name=None, builder_id=None),
        BuildablePlot('solar_isla_09', 'Mirador del Horizonte sin Fin', 'isla', 80, required_wood=75, required_stone=65, current_wood=0, current_stone=0, is_constructed=False, building_name=None, builder_id=None),
    ]
