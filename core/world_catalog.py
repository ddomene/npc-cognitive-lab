# -*- coding: utf-8 -*-
"""
Catálogo Maestro del Mundo Vivo de Aethelgard (v40).
Contiene:
- 20 Biomas / Regiones completas.
- 162 Salas / Ubicaciones detalladas con regímenes de acceso, acústica y capacidad.
- Población Completa de 205 NPCs Orgánicos (cargados desde core/data/world_catalog_npcs.json)
  con linajes, casas familiares, centros de trabajo/estudio, estados afectivos PAD, valores y horarios.
- 100 Solares Edificables distribuidos y balanceados en los biomas.
"""
import json
import os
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


_NPCS_CATALOG_PATH = os.path.join(
    os.path.dirname(os.path.abspath(__file__)),
    "data",
    "world_catalog_npcs.json",
)
_NPCS_CATALOG_RAW_JSON: Optional[str] = None


# Población completa de 205 NPCs Orgánicos cargada desde core/data/world_catalog_npcs.json
def get_all_npcs() -> List[Dict[str, Any]]:
    """Devuelve copias frescas e independientes de los 205 NPCs del catálogo JSON."""
    global _NPCS_CATALOG_RAW_JSON
    if _NPCS_CATALOG_RAW_JSON is None:
        with open(_NPCS_CATALOG_PATH, "r", encoding="utf-8") as fh:
            _NPCS_CATALOG_RAW_JSON = fh.read()
    return json.loads(_NPCS_CATALOG_RAW_JSON)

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
