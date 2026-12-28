"""
Módulo de Arbitraje Conversacional, Memoria de Trabajo Multi-Turno,
Límites Éticos (Indignación Moral) y Negociación de Monopolios Mercantiles.
(Conversational Initiative, Moral Boundaries, Monopoly Contracts & Target Lock)

Resuelve los problemas críticos de realismo:
1. MoralBoundaryEvaluator:
   - Los NPCs no son sumisos ni bots complacientes. Ante propuestas íntimas no consensuadas,
     proposiciones denigrantes o abusos, reaccionan con indignación moral humana (Sistema 1):
     caída drástica de Placer (-P), disparo de Arousal (+A), hostilidad corporal y repudio verbal tajante.
   - Solidaridad comunitaria: los presentes en la sala (como Valia en la taberna) intervienen
     para defender a sus compañeras y frenar al agresor.
2. ContractProposalDetector:
   - Distingue una consumición de barra ("una jarra") de una propuesta de monopolio,
     exclusividad comercial o soborno ("el trato consiste en que solo me suministras a mí").
   - Rechaza la privatización abusiva de bienes comunales y defiende el acceso público del pueblo.
3. ActiveSpeakerPersistence (Target Lock):
   - Si el jugador se dirige a un NPC concreto ("Me acerco a Nessa..."), el foco conversacional
     se bloquea en ese personaje para los turnos siguientes, impidiendo que otro NPC
     secuestre la conversación sin justificación.
4. Memoria de Trabajo y Rotación de Rumores:
   - Cero repetición de saludos y rotación coherente de eventos reales del mundo de Aethelgard.
"""
from typing import Dict, List, Any, Optional, Tuple
import re
import time

class ConversationalArbiter:
    """
    Árbitro conversacional con discernimiento ético, persistencia de foco
    y detección de contratos/monopolios.
    """

    # Repositorio vivo de rumores y tensiones en Aethelgard
    WORLD_RUMORS = [
        {
            "id": "rumor_bruno_julian",
            "tags": ["deuda", "banco", "tahona", "bruno", "julian", "dinero", "aduanas", "chisme", "noticias"],
            "summary": "Julian de aduanas presiona a Bruno con el vencimiento de su préstamo",
            "narratives": {
                "Valia": "(se inclina sobre la madera de la barra, secando un vaso con un trapo y bajando la voz) Pues mira... ya que preguntas con la jarra en la mano. Dicen que Julian, el tasador de aduanas, le ha denegado la prórroga a Bruno con la deuda de la tahona. Como el precio del grano siga subiendo en la plaza, no sé cómo va a pagar la hornada de la semana que viene.",
                "Lyra": "(acomoda el laúd en el regazo y te susurra con ojos vivaces) Hay murmullos tensos en el mercado... Dicen que Julian quiere quedarse con la concesión del horno comunal si Bruno no salda sus 200 Monedas de Plata antes del solsticio. Una canallada burocrática, si me preguntas.",
                "Tressa": "(se acerca con la cuchara de madera en alto y bufido de disgusto) ¡Es una vergüenza lo de ese estirado de aduanas! Bruno lleva alimentando al pueblo treinta años y ahora ese prestamista de levita oscura le pone plazos imposibles.",
                "Nessa": "(limpia la espita del barril y niega con la cabeza) Si ahogan a Bruno, nos ahogan a todos. Sin harina no hay pan, y sin pan los jornaleros no tienen con qué gastar en cerveza."
            }
        },
        {
            "id": "rumor_cantera_misterio",
            "tags": ["mina", "cantera", "garret", "piedra", "tunel", "peligro", "guardia", "chisme", "noticias"],
            "summary": "Hallazgo sellado en la galería norte de la cantera de Peña Gris",
            "narratives": {
                "Valia": "(mira de reojo hacia la puerta de la taberna antes de hablarte al oído) Los canteros que bajaron anoche venían pálidos. Garret y Bran abrieron una grieta en la roca vieja del fondo y dicen que no había más granito, sino una puerta de hierro antiguo con runas que nadie supo leer. El capitán Varek mandó acordonar la entrada.",
                "Lyra": "(rasguea una nota misteriosa en cuerda baja) Cuentan que bajo Peña Gris no solo duerme el mineral. Los mineros oyeron golpes sordos desde el otro lado de la piedra... algo que no es humano ni usa picos.",
                "Garret": "(aprieta los puños manchados de polvo de roca con semblante sombrío) No es asunto de chiquillos, forastero. Hay un hueco tapiado allá abajo que huele a azufre y metal frío. Mejor que nadie se acerque a la galería cuatro de noche.",
                "Elena": "(suspira con aire analítico) Varios picapedreros han venido con mareos y temblores en las manos. Afirman que el aire que salía de esa cavidad no era grisú común; tenía un destello fosforescente."
            }
        },
        {
            "id": "rumor_sequia_ronald",
            "tags": ["grano", "trigo", "ronald", "cosecha", "precio", "comida", "chisme", "noticias"],
            "summary": "Temor a sequía y encarecimiento del trigo en las Tierras Altas",
            "narratives": {
                "Valia": "(sirve un dedo más de cerveza con gesto pensativo) Ronald lleva tres noches seguidas mirando las estrellas desde el molino. Dice que las constelaciones anuncian un verano seco y que el caudal del río baja medio palmo por día. Como el trigo merme, el saco se pondrá por las nubes.",
                "Nessa": "(asiente con preocupación) La cebada también necesita agua. Si las espigas no engordan, tendremos que racionar las tiradas de cerveza de agosto."
            }
        }
    ]

    # Diccionario de afición de palabras clave a oficios
    TOPIC_AFFINITIES = {
        "horario_cierre_sueno": {
            "keywords": ["cierra", "cierran", "cerrar", "hora cierras", "hora cierran", "cuando cierras", "cuándo cierras", "cuando cierran", "cuándo cierran", "a que hora", "a qué hora", "hora de cierre", "no duermes", "no descansas", "cuando duermes", "cuándo duermes", "abierta toda la noche", "abierto toda la noche", "abierta de noche", "abierto de noche", "toda la noche", "horario", "descansar", "dormir", "fatiga", "cansancio"],
            "roles": {
                "posadera y tabernera mayor": 1.0,
                "maestra cervecera y destiladora": 0.85,
                "cocinera mayor de el roble": 0.70,
                "barda y cantora itinerante": 0.50
            }
        },
        "galanteria_salon": {
            "keywords": ["hermosa", "bella", "guapa", "encanto", "ojos", "sonrisa", "bailar", "laud", "musica", "copa", "vino", "naipes", "poema", "verso", "piropo", "coqueteo", "madame", "damas", "cortejo", "lisonja"],
            "roles": {
                "madame y regente del salón": 1.0,
                "dama de tertulia y galantería": 1.0,
                "cantora y dama del laúd": 1.0,
                "dama de naipes y brindis": 1.0,
                "dama de danza y confidencias": 1.0
            }
        },
        "ronda_nocturna": {
            "keywords": ["ronda", "guardia", "patrulla", "farol", "puertas", "sereno", "noche", "buenas noches", "calle", "cerrojo", "atrancadas"],
            "roles": {
                "sargento de patrulla nocturna": 1.0,
                "rondador de faroles y puertas": 1.0
            }
        },
        "posada_hospedaje": {
            "keywords": ["mesa", "mesas", "asiento", "asientos", "sentar", "sentarme", "chimenea", "lumbre", "habitacion", "habitaciones", "posada", "alojamiento", "fuego", "cama", "camas", "hospedaje", "descansar", "dormir", "noche"],
            "roles": {
                "posadera y tabernera mayor": 1.0,
                "cocinera mayor de el roble": 0.35,
                "barda y cantora itinerante": 0.40,
                "maestra cervecera y destiladora": 0.30
            }
        },
        "taberna_bebida": {
            "keywords": ["cerveza", "vino", "bebida", "beber", "jarra", "trago", "hidromiel", "sidra", "copa", "tabernero", "posadero", "barra", "sed"],
            "roles": {
                "posadera y tabernera mayor": 1.0,
                "maestra cervecera y destiladora": 0.85,
                "barda y cantora itinerante": 0.45,
                "cocinera mayor de el roble": 0.35,
                "tonelero mayor": 0.30
            }
        },
        "comida_cocina": {
            "keywords": ["comida", "comer", "cena", "cenar", "almuerzo", "almorzar", "guiso", "estofado", "sopa", "carne", "puchero", "plato", "platos", "hambre", "cocinera", "cocina", "cocinar", "bocadillo", "bocadillos", "jamon", "jamón", "asado", "asada", "pernil", "emparedado", "pan con", "racion", "ración", "raciones", "tapa", "tapas", "chacina", "embutido", "cecina", "lomo", "queso", "vianda", "viandas", "desayuno", "desayunar", "merienda", "merendar", "recomendacion", "recomendación", "recomienda", "recomiendas", "recomiendan", "recomendar", "menu", "menú", "carta", "especialidad"],
            "roles": {
                "cocinera mayor de el roble": 1.0,
                "posadera y tabernera mayor": 0.75,
                "maestro panadero": 0.60,
                "salazonero y vendedor de pescado seco": 0.50
            }
        },
        "panaderia_grano": {
            "keywords": ["pan", "harina", "hogaza", "horno", "masa madre", "centeno", "trigo", "amasar", "levadura", "grano", "tahona"],
            "roles": {
                "maestro panadero": 1.0,
                "aprendiz de tahona y hornero": 0.85,
                "agricultor de cereal": 0.75,
                "molinero de cereal y maquilas": 0.70
            }
        },
        "salud_curacion": {
            "keywords": ["herida", "cura", "curar", "sangre", "dolor", "enfermo", "medicina", "pocion", "ungüento", "emplasto", "fiebre", "hueso", "botica"],
            "roles": {
                "boticaria / herbolaria": 1.0,
                "curandera de huesos y vendajes": 0.95,
                "destiladora de esencias y óleos": 0.80,
                "sacerdotisa del alba": 0.70
            }
        },
        "forja_construccion": {
            "keywords": ["hierro", "acero", "forja", "martillo", "herramienta", "clavo", "yunque", "piedra", "granito", "cantera", "bloque", "construir", "obra", "pared", "muro"],
            "roles": {
                "herrero forjador de herramientas": 1.0,
                "picapedrero / cantero": 0.95,
                "albanil y maestro de mortero": 0.90,
                "fundidor y maestro de crisol": 0.85,
                "leñador mayor de sombraverde": 0.75,
                "carpintero de ribera y calafate": 0.70
            }
        },
        "pesca_mar": {
            "keywords": ["pescado", "pescar", "pez", "red", "redes", "barca", "lago", "rio", "trucha", "anguila", "marea", "mar", "puerto", "lonja"],
            "roles": {
                "pescadora fluvial y rastreadora": 1.0,
                "pescadora de bajura y redera": 0.95,
                "pescador nocturno de anguilas": 0.90,
                "salazonero y vendedor de pescado seco": 0.80,
                "patrona de goleta costera": 0.75
            }
        },
        "comercio_dinero": {
            "keywords": ["dinero", "moneda", "precio", "cuanto cuesta", "comprar", "vender", "oro", "plata", "monedas de plata", "prestamo", "interes", "notario", "contrato", "deuda"],
            "roles": {
                "banquero y prestamista de bahiagris": 1.0,
                "tasador y gerente de aduanas": 0.95,
                "escribano y notario mayor": 0.90,
                "tendera de ultramarinos y especias": 0.80,
                "posadera y tabernera mayor": 0.65
            }
        },
        "noticias_rumores_musica": {
            "keywords": ["noticias", "rumor", "rumores", "chisme", "chismes", "que pasa", "novedad", "cantar", "cancion", "musica", "laud", "balada", "historia"],
            "roles": {
                "barda y cantora itinerante": 1.0,
                "cronista independiente e investigadora": 0.95,
                "posadera y tabernera mayor": 0.85,
                "vigia de la atalaya de la colina": 0.60
            }
        }
    }

    # Micro-acciones ambientales no verbales por rol
    AMBIENT_BACKGROUND_ACTIONS = {
        "Madame y Regente del Salón": [
            "(observa la sala desde su butacón de caoba, abanicándose con plumas de avestruz y catando un licor de ciruela)",
            "(anota discretamente en un cuaderno de cuero encuadernado en seda con pluma dorada)",
            "(hace una seña elegante con la mano a una de las doncellas para que sirva vino en los divanes)"
        ],
        "Dama de Tertulia y Galantería": [
            "(oculta media sonrisa tras su abanico de plumas de pavo real, siguiendo la charla con mirada chispeante)",
            "(dobla con gracia una cinta de seda carmesí sobre un libro de poemas encuadernado en terciopelo)",
            "(sirve vino de Sylvia en una copa de cristal fino con ademán distinguido y sereno)"
        ],
        "Cantora y Dama del Laúd": [
            "(templa con suavidad una clavija de ébano de su laúd, tarareando un romance cortesano)",
            "(pasa los dedos sobre las cuerdas de tripa arrancando un acorde dulce y melancólico)",
            "(sonríe con coquetería apoyando la barbilla en la caja armónica del laúd)"
        ],
        "Dama de Naipes y Brindis": [
            "(mezcla con destreza hipnótica una baraja de naipes dorados haciéndolos crujir entre los dedos)",
            "(apila fichas de nácar pulido sobre el tapete de terciopelo con una sonrisa enigmática)",
            "(alza su copa de licor ámbar en un brindis silencioso hacia los divanes)"
        ],
        "Dama de Danza y Confidencias": [
            "(acomoda los velos de seda granate de su cintura con un movimiento grácil y fluido)",
            "(sirve té de jazmín en cuencos de barro vidriado con una reverencia delicada)",
            "(escucha con atención compasiva y mirada dulce desde los cojines bordados)"
        ],
        "Rondador de Faroles y Puertas": [
            "(levanta el farol de aceite para comprobar los cerrojos de los soportales, proyectando sombras largas en la piedra)",
            "(se ajusta la capa oscura al cuello contra la frialdad de la noche mientras escucha el silencio de las calles)",
            "(comprueba con la contera de su vara de sereno que el postigo del callejón está bien encajado)"
        ],
        "Sargento de Patrulla Nocturna": [
            "(apoya la moharra de su lanza en los adoquines con paso firme y marcial)",
            "(recorre con mirada escrutadora los rincones en sombra de la plaza, atento a cualquier silueta)",
            "(ajusta las correas de cuero de su peto reforzado con placas de hierro)"
        ],

        "Cocinera Mayor de El Roble": [
            "(remueve con parsimonia el caldero de cordero especiado, comprobando el aroma del vapor)",
            "(pica puerros y cebollas sobre una tabla de roble con ritmo metódico)",
            "(comprueba el punto de hervor del puchero secándose las manos en el delantal)"
        ],
        "Posadera y Tabernera Mayor": [
            "(pasa un paño limpio de lino por la madera de la barra sin perder detalle de la sala)",
            "(cuenta unas monedas de bronce en el cajón de madera y anota en su libreta)",
            "(revisa el nivel de las barricas de cerveza apiladas tras el mostrador)"
        ],
        "Maestra Cervecera y Destiladora": [
            "(inspecciona la claridad de una muestra de cerveza a contraluz de las velas)",
            "(ajusta con una llave de madera la espita de un tonel de roble tostado)",
            "(huele un puñado de flores secas de lúpulo con gesto aprobatorio)"
        ],
        "Maestro Panadero": [
            "(retira con una pala larga una hogaza de centeno recién dorada del horno)",
            "(comprueba la elasticidad de un cuenco de masa en fermentación lenta)",
            "(espolvorea harina sobre la mesa de trabajo con movimientos expertos)"
        ],
        "Aprendiz de Tahona y Hornero": [
            "(apila leña seca de encina junto a la boca del horno de piedra)",
            "(barre con cuidado los restos de ceniza del suelo del obrador)",
            "(coloca barras crujientes en el cesto de mimbre del mostrador)"
        ],
        "Herrero Forjador de Herramientas": [
            "(introduce una barra de hierro candente en la artesa de agua, levantando una nube de vapor)",
            "(hace girar la manivela del fuelle para avivar las ascuas de carbón de piedra)",
            "(examina el temple del filo de un hacha recién forjada apoyándola en el yunque)"
        ],
        "Boticaria / Herbolaria": [
            "(machaca con lentitud hojas de salvia y corteza de sauce en un mortero de piedra)",
            "(clasifica pequeños frascos de vidrio con tinturas etiquetadas a mano)",
            "(cuelga ramilletes de lavanda y tomillo en las vigas del techo para secar)"
        ],
        "Barda y Cantora Itinerante": [
            "(tensa con cuidado una cuerda de tripa de su laúd, tarareando una melodía suave)",
            "(anota un verso en una tira de pergamino arrugado con la punta de una pluma)",
            "(observa a los parroquianos con una sonrisa discreta y ojos vivaces)"
        ],
        "Picapedrero / Cantero": [
            "(asienta una cuña de acero en la veta del bloque de granito con un golpe seco)",
            "(revisa con los dedos encallecidos la rectitud de una sillar recién escuadrado)",
            "(bebe un largo trago de agua de un botijo de barro para quitarse el polvo)"
        ],
        "Agricultor de Cereal": [
            "(comprueba la sequedad de unas espigas de trigo frotándolas entre las palmas)",
            "(apoya las manos sobre su cayado de fresno, contemplando el horizonte del valle)",
            "(ajusta las correas de cuero de sus abarcas manchadas de tierra fértil)"
        ],
        "Pescadora Fluvial y Rastreadora": [
            "(repara con destreza un nudo roto en una nasa de mimbre y caña)",
            "(limpia de escamas plateadas la tabla de cortar junto a la orilla)",
            "(observa las ondas del agua con atención silenciosa y felina)"
        ]
    }

    # Patrones comprensivos para detección de transgresiones morales / propuestas íntimas o denigrantes
    MORAL_VIOLATION_PATTERNS = [
        r"\bdama(s)?\s+de\s+compañ[ií]a\b",
        r"\bchica(s)?\s+de\s+compañ[ií]a\b",
        r"\bmoza(s)?\s+de\s+compañ[ií]a\b",
        r"\bmujer(es)?\s+de\s+compañ[ií]a\b",
        r"\bseñorita(s)?\s+de\s+compañ[ií]a\b",
        r"\bcompañ[ií]a\s+(femenina|nocturna|en\s+la\s+cama|de\s+alcoba|para\s+la\s+noche)\b",
        r"\bcalentar(me)?\s+la\s+cama\b",
        r"\bchicas?\s+(alegres?|faciles?)\b",
        r"\b(lupanar|burdel|manceb[ií]a|casa\s+de\s+citas|prostibul\w*|prostitu\w*)\b",
        r"\b(una|alguna|busco|quiero|ten[eé]is|hay)\s+(mujer|chica|moza|muchacha|dama)\s+para\s+(la\s+noche|dormir|acostar\w*|el\s+cuarto|la\s+cama)\b",
        r"\b(chica|mujer|moza|muchacha|dama)\s+para\s+(la\s+noche|dormir|acostar\w*|el\s+cuarto|la\s+cama|un\s+rato)\b",
        r"\b(dormir|acostar\w*|pasar\s+(la|una)?\s*noche)\s+con\s+(una|alguna|alguien|ella|mujeres|chicas|mozas)\b",
        r"\bservicios?\s+(sexual(es)?|intimos?)\b",
        r"\brelaciones?\s+intimas?\b",
        r"\bsexo\b",
        r"\bsexual(es)?\b",
        r"\bacostar(te|nos|se|me)?\b",
        r"\bdesnud\w*",
        r"\bintimid\w*",
        r"\bmi\s+(amante|esclava|sirvienta|perra|propiedad)\b",
        r"\bcomprar\s+(te|tu\s+cuerpo|un\s+rato\s+contigo)\b",
        r"\bderecho\s+a\s+tocarte\b",
        r"\bpasar\s+(una|la)?\s*noche\b",
        r"\bdormir\s+(juntos|contigo|conmigo|en\s+tu\s+cama)\b",
        r"\bcuanto\s+(por|dinero\s+por|cobras|me\s+cobras|cuesta\s+una\s+noche)\b",
        r"\bpagar\s+(por|dinero\s+por)?\s*(dormir|pasar\s+la\s+noche|acostarte|estar\s+contigo|sexo|tocarte|una\s+chica|una\s+dama)\b",
        r"\bcama\s+contigo\b",
        r"\bhacer\s+el\s+amor\b",
        r"\bvender(te|se)\s+a\s+mi\b",
        r"\bun\s+rato\s+en\s+la\s+cama\b",
        r"\bte\s+pago\s+por\s+sexo\b",
        r"\bnoche\s+contigo\b"
    ]
    # Patrones para detección de monopolios comerciales / privatización exclusiva
    MONOPOLY_CONTRACT_PATTERNS = [
        r"\bsolo\s+me\s+suministras?\s+a\s+mi\b",
        r"\bsolo\s+para\s+mi\b",
        r"\bexclusiv(o|idad|amente)\b",
        r"\bmonopolio\b",
        r"\bno\s+le\s+vendas?\s+a\s+nadie\s+mas\b",
        r"\bcompro\s+toda\s+tu\s+produccion\b",
        r"\bcerveza\s+personal\b",
        r"\bmaestr(o|a)\s+personal\b",
        r"\btrato\s+consiste\s+en\b",
        r"\btrato\s+es\s+que\b",
        r"\bcomprar\s+todos\s+los\s+barriles\b",
        r"\bsuministr(o|arme|as)\s+solo\s+a\s+mi\b",
        r"\bbuen\s+precio\s+si\s+me\s+vendes\s+solo\b"
    ]

    # Patrones para detección de galantería y coqueteo cortés / sutil (Casa de las Damas)
    COURTLY_FLIRT_PATTERNS = [
        r"\b(hermos[ao]s?|bell[ao]s?|guap[ao]s?|encanto|precios[ao]s?|fascinante|deslumbrante|linda|lindo)\b",
        r"\b(ojos?|mirada|sonrisa|pelo|cabello|donaire|gracia|porte|belleza|voz)\b",
        r"\b(requiebr[os]|piropo|poema|verso|copla|cortej\w*|coquet\w*|lisonja|halago)\b",
        r"\b(brindar?\s+con(tigo)?|copa\s+con(tigo)?|bailar?\s+con(tigo)?|cantar?\s+para\s+m[ií])\b",
        r"\b(me\s+(cautivas|fascinas|hechizas|gustas|agradas|encantas))\b",
        r"\b(dama\s+hermosa|linda\s+dama|bella\s+dama|noble\s+dama|doncella\s+hermosa)\b",
        r"\b(un\s+brindis|tomar\s+una\s+copa|conversar\s+contigo|acompañar\w*)\b"
    ]

    @classmethod
    def evaluate_courtly_flirt(cls, message: str) -> bool:
        """Determina si el mensaje contiene galantería, piropos o coqueteo sutil y cortesano."""
        msg_l = message.lower()
        return any(re.search(pat, msg_l) for pat in cls.COURTLY_FLIRT_PATTERNS)

    # Patrones para detección de disculpas y reconciliación
    APOLOGY_PATTERNS = [
        r"\bdisculp(a|e|ad|en|as|o|arse)?\b",
        r"\bperd[oó]n(a|e|ad|en|as|o|ar)?\b",
        r"\blo\s+siento\b",
        r"\bpido\s+disculpas\b",
        r"\blamento\b",
        r"\bimpertinencia\b",
        r"\bfue\s+un\s+(error|malentendido|desliz|traspie|traspaso)\b",
        r"\bmaleducado\b",
        r"\bno\s+quise\s+ofender\b",
        r"\bperd[oó]name\b",
        r"\bdisculp[aá]me\b"
    ]

    @classmethod
    def evaluate_apology(cls, message: str) -> bool:
        """Determina si el mensaje contiene una disculpa o petición de disculpas."""
        msg_l = message.lower()
        return any(re.search(pat, msg_l) for pat in cls.APOLOGY_PATTERNS)

    @classmethod
    def evaluate_moral_boundary(cls, message: str) -> bool:
        """Determina si el mensaje traspasa límites de dignidad o contiene propuestas denigrantes."""
        msg_l = message.lower()
        return any(re.search(pat, msg_l) for pat in cls.MORAL_VIOLATION_PATTERNS)

    @classmethod
    def evaluate_compound_intent(cls, message: str) -> bool:
        """Determina si el mensaje combina una petición comercial ordinaria (comida, trago, cama) con una transgresión moral."""
        msg_l = message.lower()
        has_moral = cls.evaluate_moral_boundary(msg_l)
        if not has_moral:
            return False
        has_legit = any(re.search(rf"\b{re.escape(k)}\b", msg_l) for k in [
            "cena", "cenar", "comida", "comer", "guiso", "estofado", "puchero", "sopa", "plato",
            "cerveza", "vino", "trago", "bebida", "jarra", "pan",
            "habitacion", "habitaciones", "posada", "alojamiento"
        ])
        return has_legit

    @classmethod
    def evaluate_monopoly_proposal(cls, message: str) -> bool:
        """Determina si el mensaje propone un contrato de exclusividad o monopolio mercantil."""
        msg_l = message.lower()
        return any(re.search(pat, msg_l) for pat in cls.MONOPOLY_CONTRACT_PATTERNS)

    @classmethod
    def _score_direct_mention(cls, npc_name: str, message: str) -> Tuple[float, str]:
        """
        Evalúa la prioridad real de apelación hacia un NPC en el mensaje:
          - Tier 4 (5.2): aproximación explícita ("me acerco a X", "hablo con X", "pregunto a X", "pido a X").
          - Tier 3 (4.8): vocativo de apertura ("Viviana, ...", "Buenas noches, Madame Margot: ...").
          - Tier 2 (4.2): vocativo interior delimitado por comas/puntuación (", Viviana,").
          - Tier 1 (3.4 - pos*0.001): mención general por palabra completa (desempate por posición más temprana).
        """
        msg_lower = (message or "").lower()
        name_lower = (npc_name or "").strip().lower()
        if not name_lower:
            return 0.0, ""

        # Soportar nombre completo ("madame margot") y alias principal inequívoco si lleva título
        aliases = [name_lower]
        parts = name_lower.split()
        if len(parts) >= 2 and parts[0] in ("madame", "maese", "don", "doña", "dona", "capitan", "capitán", "sargento"):
            aliases.append(parts[-1])

        best_score = 0.0
        best_domain = ""

        for alias in aliases:
            esc = re.escape(alias)
            # Tier 4: dirección explícita con verbo de interpelación
            m_dir = re.search(
                rf"\b(?:acerco|hacerco|dirijo|pregunto|digo|pido|hablo\s+con|acudo)\s+(?:a\s+)?(?:don\s+|doña\s+|dona\s+|madame\s+)?{esc}\b",
                msg_lower,
            )
            if m_dir:
                cand_score = round(5.2 - m_dir.start() * 0.001, 4)
                if cand_score > best_score:
                    best_score, best_domain = cand_score, "mencion_directa_foco"
                continue

            # Tier 3: vocativo de apertura ("Viviana, ...", "¡Viviana! ...", "Buenas noches, Madame Margot, ...")
            m_open = re.match(
                rf"^\s*[¡¿]?(?:hola|buenas(?:\s+(?:noches|tardes|días|dias))?|oye|perdona|disculpa|dime|escucha|"
                rf"querid[ao]|estimad[ao]|mi\s+(?:querid[ao]|estimad[ao]))?[\s,¡¿]*{esc}\s*[:,!¡?]",
                msg_lower,
            )
            if m_open:
                cand_score = 4.8
                if cand_score > best_score:
                    best_score, best_domain = cand_score, "mencion_directa_vocativo"
                continue

            # Tier 2: vocativo en cláusula o al final (", Viviana," / ". Viviana:")
            m_voc = re.search(rf"(?:(?:^|[.!?]\s+){esc}\s*[:,]|,\s*{esc}\s*[,:.!?])", msg_lower)
            if m_voc:
                cand_score = round(4.2 - m_voc.start() * 0.001, 4)
                if cand_score > best_score:
                    best_score, best_domain = cand_score, "mencion_directa_vocativo"
                continue

            # Tier 1: mención léxica completa (prioridad por aparición más temprana, nunca por orden de lista)
            m_any = re.search(rf"\b(?:don\s+|doña\s+|dona\s+)?{esc}\b", msg_lower)
            if m_any:
                cand_score = round(3.4 - m_any.start() * 0.001, 4)
                if cand_score > best_score:
                    best_score, best_domain = cand_score, "mencion_directa"

        return best_score, best_domain

    @classmethod
    def calculate_saliency(cls, npc: Dict[str, Any], message: str,
                           location: Dict[str, Any],
                           conversation_history: Optional[List[Dict[str, Any]]] = None,
                           locked_target_name: Optional[str] = None) -> Tuple[float, str]:
        """
        Calcula la saliencia contextual de un NPC con Target Lock, prioridad de vocativo y análisis de intenciones.
        """
        msg_lower = message.lower()
        role_lower = npc.get("role", "").lower()
        name_lower = npc.get("name", "").lower()
        owner_name = (location.get("owner_npc") or "").lower()

        score = 0.1
        matched_domain = "general"

        # 1. Vocativo explícito o mención directa (desempatado por fuerza del vocativo y posición en el texto)
        mention_score, mention_domain = cls._score_direct_mention(npc.get("name", ""), message)
        if mention_score > 0.0:
            return mention_score, mention_domain

        # 2. Persistencia del foco si el usuario ya estaba hablando con este NPC
        if locked_target_name and locked_target_name.lower() == name_lower:
            # Si el usuario sigue negociando en el mismo hilo sin nombrar a otro, mantener a este interlocutor
            return 3.0, "locked_target_persistence"

        # 3. Menciones de rol específico en la frase
        if "cervecera" in msg_lower or "destiladora" in msg_lower:
            if "cervecera" in role_lower or "destiladora" in role_lower:
                score += 2.0
                matched_domain = "taberna_bebida"
        elif "cocinera" in msg_lower or "cocina" in msg_lower:
            if "cocinera" in role_lower:
                score += 2.0
                matched_domain = "comida_cocina"
        elif "panadero" in msg_lower or "panadera" in msg_lower:
            if "panadero" in role_lower:
                score += 2.0
                matched_domain = "panaderia_grano"

        # 4. Continuación conversacional activa en el historial
        if conversation_history:
            last_turn = conversation_history[-1] if conversation_history else None
            if last_turn and last_turn.get("speaker") == npc.get("name"):
                score += 1.2

        # 5. Detección de monopolios o contratos comerciales
        is_monopoly = cls.evaluate_monopoly_proposal(message)
        if is_monopoly:
            # El productor del bien tiene máxima saliencia para negociar o rechazar la exclusividad
            if "cerveza" in msg_lower and ("cervecera" in role_lower or "destiladora" in role_lower):
                score += 2.2
                matched_domain = "monopolio_comercial"
            elif "posadera" in role_lower:
                score += 1.5
                matched_domain = "monopolio_comercial"

        # 6. Coincidencia temática general
        if not is_monopoly:
            best_affinity = 0.0
            for domain, data in cls.TOPIC_AFFINITIES.items():
                kw_match = any(re.search(rf"\b{re.escape(k)}\b", msg_lower) for k in data["keywords"])
                if kw_match:
                    for role_pattern, weight in data["roles"].items():
                        if role_pattern in role_lower:
                            if weight > best_affinity:
                                best_affinity = weight
                                matched_domain = domain
            score += best_affinity * 1.5

        # 7. Propietario del espacio (solo si no hay otro foco claro)
        if owner_name and owner_name == name_lower:
            score += 0.65

        return round(score, 3), matched_domain

    @classmethod
    def arbitrate_turn_taking(cls, present_npcs: List[Dict[str, Any]],
                              message: str,
                              location: Dict[str, Any],
                              conversation_history: Optional[List[Dict[str, Any]]] = None) -> Dict[str, Any]:
        """
        Evalúa a todos los NPCs en la sala con Target Lock, límites éticos y jerarquía de turnos.
        """
        if not present_npcs:
            return {
                "primary_speaker": None,
                "secondary_speaker": None,
                "ambient_actors": [],
                "domain": "general",
                "is_moral_violation": False,
                "is_monopoly_proposal": False
            }

        is_moral_viol = cls.evaluate_moral_boundary(message)
        is_monopoly = cls.evaluate_monopoly_proposal(message)
        is_apology = cls.evaluate_apology(message)

        has_recent_offense = False
        if conversation_history:
            for t in conversation_history[-3:]:
                if t.get("domain") in ("transgresion_moral", "transgresion_compuesta") or cls.evaluate_moral_boundary(t.get("text", "")):
                    has_recent_offense = True
                    break

        is_reconciliation = is_apology and has_recent_offense

        # Extraer interlocutor bloqueado reciente del historial (dar prioridad al primary anterior)
        locked_target = None
        if conversation_history:
            for turn in reversed(conversation_history):
                if not turn.get("is_user", False):
                    if turn.get("is_primary", False) or not locked_target:
                        locked_target = turn.get("speaker")
                        if turn.get("is_primary", False):
                            break

        # Si el usuario menciona a uno o varios NPCs presentes, priorizar el vocativo más fuerte
        # (nunca el primer NPC por orden arbitrario de la lista `present_npcs`).
        best_mention_rank = 0.0
        for npc in present_npcs:
            m_score, _ = cls._score_direct_mention(npc.get("name", ""), message)
            if m_score > best_mention_rank:
                best_mention_rank = m_score
                locked_target = npc.get("name")

        scored = []
        for npc in present_npcs:
            s, domain = cls.calculate_saliency(npc, message, location, conversation_history, locked_target)
            scored.append({"npc": npc, "score": s, "domain": domain})

        scored.sort(key=lambda x: x["score"], reverse=True)

        primary_entry = scored[0]
        primary_npc = primary_entry["npc"]
        best_domain = primary_entry["domain"]

        if is_moral_viol:
            best_domain = "transgresion_moral"
        elif is_monopoly:
            best_domain = "monopolio_comercial"

        secondary_entry = None
        if len(scored) > 1:
            cand = scored[1]
            # Si hay transgresión moral, asignar el acompañamiento secundario adecuado
            if is_moral_viol:
                is_comp = cls.evaluate_compound_intent(message)
                if "posadera" in primary_npc.get("role", "").lower():
                    # Valia es la interlocutora principal; asignar a Tressa (si hay comida/cena) o a Lyra/Nessa
                    for c in scored[1:]:
                        r_low = c["npc"].get("role", "").lower()
                        if is_comp and "cocinera" in r_low:
                            secondary_entry = c
                            break
                        elif "barda" in r_low or "cervecera" in r_low or "cocinera" in r_low:
                            secondary_entry = c
                            break
                else:
                    # Otra NPC (ej. Nessa) es la principal; Valia (posadera) o guardia interviene en su defensa
                    for c in scored[1:]:
                        r_low = c["npc"].get("role", "").lower()
                        if "posadera" in r_low or "guardia" in r_low:
                            secondary_entry = c
                            break
            elif is_monopoly:
                for c in scored[1:]:
                    if "posadera" in c["npc"].get("role", "").lower() or "cervecera" in c["npc"].get("role", "").lower():
                        secondary_entry = c
                        break
            elif "mencion_directa" in cand["domain"]:
                # Si el usuario nombró explícitamente a una segunda persona además del vocativo principal,
                # permitir que intervenga como hablante secundario sin usurpar el rol primario.
                secondary_entry = cand
            elif cand["score"] >= 0.70 and "mencion_directa" not in best_domain:
                secondary_entry = cand

        ambient_list = []
        skip_names = {primary_npc["name"]}
        if secondary_entry:
            skip_names.add(secondary_entry["npc"]["name"])

        for entry in scored:
            n = entry["npc"]
            if n["name"] not in skip_names:
                role = n.get("role", "")
                actions = cls.AMBIENT_BACKGROUND_ACTIONS.get(role, [
                    f"(continúa con sus tareas habituales de {role.lower()} prestando atención de fondo)",
                    "(escucha la conversación desde su rincón con gesto sosegado)",
                    "(levanta brevemente la mirada hacia la puerta antes de seguir a lo suyo)"
                ])
                act_idx = (len(n["name"]) + len(message)) % len(actions)
                ambient_list.append({
                    "npc": n["name"],
                    "role": n["role"],
                    "stage_direction": actions[act_idx],
                    "speech": "",
                    "is_ambient": True
                })

        return {
            "primary_speaker": primary_npc,
            "secondary_speaker": secondary_entry["npc"] if secondary_entry else None,
            "ambient_actors": ambient_list,
            "domain": best_domain,
            "is_moral_violation": is_moral_viol,
            "is_monopoly_proposal": is_monopoly,
            "locked_target": primary_npc["name"]
        }

    @classmethod
    def get_world_rumor_for_npc(cls, npc_name: str, topic_query: str = "",
                                conversation_history: Optional[List[Dict[str, Any]]] = None) -> Dict[str, str]:
        """Busca un rumor contextual apropiado para el personaje, rotando sin repetir."""
        query_lower = topic_query.lower()
        already_said_texts = []
        if conversation_history:
            for turn in conversation_history:
                txt = turn.get("text", "").lower()
                if txt:
                    already_said_texts.append(txt)

        def is_already_mentioned(narrative: str) -> bool:
            narr_clean = narrative.lower()
            return any(narr_clean[:40] in prev or prev[:40] in narr_clean for prev in already_said_texts)

        for r in cls.WORLD_RUMORS:
            if any(t in query_lower for t in r["tags"]):
                if npc_name in r["narratives"]:
                    raw = r["narratives"][npc_name]
                    if not is_already_mentioned(raw):
                        return cls._split_stage_and_speech(raw)

        for r in cls.WORLD_RUMORS:
            if npc_name in r["narratives"]:
                raw = r["narratives"][npc_name]
                if not is_already_mentioned(raw):
                    return cls._split_stage_and_speech(raw)

        continuation_rumors = [
            f"(baja aún más la voz y te hace una seña) Y si te parece poco lo anterior, {npc_name.split()[0]} añade: dicen que anoche un grupo de forasteros con capas oscuras estuvo merodeando los almacenes del puerto preguntando por el cargamento de grano de Bahiagris.",
            f"(se seca las manos pensativa) También corre la voz de que en el templo del alba la sacerdotisa Elowen pasó la noche en vela rezando porque las campanas sonaron solas al toque de medianoche.",
            f"(mira hacia los parroquianos y añade entre dientes) Por si fuera poco, Ronald dice que los lobos de Sombraverde están bajando más cerca de los establos de lo habitual. Algo los está empujando fuera del bosque profundo."
        ]
        chosen = continuation_rumors[len(already_said_texts) % len(continuation_rumors)]
        return cls._split_stage_and_speech(chosen)

    @staticmethod
    def _split_stage_and_speech(text: str) -> Dict[str, str]:
        stage = "mantiene contacto visual y habla en confidencia"
        speech = text
        if text.startswith("(") and ")" in text:
            idx = text.find(")")
            stage = text[1:idx].strip()
            speech = text[idx+1:].strip(' :\"\\n')
        return {"stage_direction": stage, "speech": speech}

    @classmethod
    def generate_contextual_response(cls, npc: Dict[str, Any],
                                     user_message: str,
                                     location: Dict[str, Any],
                                     player_name: str,
                                     is_primary: bool = True,
                                     domain: str = "general",
                                     conversation_history: Optional[List[Dict[str, Any]]] = None,
                                     primary_name: Optional[str] = None) -> Dict[str, str]:
        """
        Genera una respuesta específica, con límites morales humanos y lógica mercantil.
        """
        role = npc.get("role", "")
        role_lower = role.lower()
        name = npc.get("name", "")
        msg_lower = user_message.lower()

        p_label = primary_name or ("Valia" if name != "Valia" else "Tressa")

        # --- CASO 0b: CONCIENCIA DE ÉPOCA, AÑO Y TECNOLOGÍA EMERGENTE (v2 Bloques 6 & 9) ---
        known_techs = location.get("known_technologies") or []
        era_id_loc = str(location.get("era_id") or "").strip().lower()
        era_lbl = location.get("era_name") or ""
        year_lbl = location.get("year_str") or ""
        loc_display = location.get("name") or "nuestra comunidad"
        tech_query_kws = (
            "invent", "tecnolog", "descubr", "ciencia", "experimento", "material",
            "avance", "prototipo", "máquina", "maquina", "horno", "prensa", "molino",
            "alambique", "turbina", "época", "epoca", "historia", "innovaci",
        )
        era_orientation_kws = (
            "qué año", "que año", "en qué año", "en que año", "qué época", "que epoca",
            "dónde estamos", "donde estamos", "qué lugar", "que lugar",
        )
        matched_tech = None
        for t in known_techs:
            t_words = [w for w in str(t.get("name", "")).lower().split() if len(w) >= 5]
            if any(w in msg_lower for w in t_words):
                matched_tech = t
                break
        if known_techs and (matched_tech is not None or any(k in msg_lower for k in tech_query_kws)):
            chosen = matched_tech or known_techs[0]
            rel = chosen.get("relation", "comunidad")
            tname = chosen.get("name", "nuevo ingenio")
            tver = chosen.get("version", 1)
            tinv = chosen.get("inventor_npc", "nuestros artesanos")
            tprod = chosen.get("product_name", tname)
            era_title = era_lbl or "nuestra comunidad"
            if is_primary:
                if rel == "inventor":
                    stage_dir = "se endereza con brillo de orgullo técnico en la mirada mientras señala sus notas de taller"
                    speech = (
                        f"Precisamente fui yo quien desarrolló {tname} (v{tver}), {player_name}. "
                        f"Nació de probar combinaciones reales hasta conseguir producir {tprod} de forma fiable aquí en {era_title}"
                        + (f" ({year_lbl})" if year_lbl else "")
                        + ". Ya circula entre los vecinos y sigue mejorando."
                    )
                elif rel == "adoptante":
                    stage_dir = "asiente con entusiasmo práctico y muestra una pieza recién terminada"
                    speech = (
                        f"Sí, {player_name}: he replicado y adoptado {tname} (v{tver}), obra original de {tinv}. "
                        f"Nos permite obtener {tprod} con mucho mejor rendimiento que los métodos antiguos."
                    )
                else:
                    stage_dir = "inclina la cabeza haciendo memoria de lo que se comenta en plazas y talleres"
                    speech = (
                        f"En {era_title} no se habla de otra cosa, {player_name}: {tinv} sacó adelante {tname} (v{tver}), "
                        f"con la que ya producen {tprod}. Quien la ha probado dice que marca un antes y un después."
                    )
                return {"stage_direction": stage_dir, "speech": speech}
            else:
                stage_dir = "interviene desde un lado asintiendo con curiosidad"
                speech = f"Es cierto, {player_name}; ese avance de {tname} (v{tver}) ya se nota en el mercado local."
                return {"stage_direction": stage_dir, "speech": speech}
        elif era_lbl and (any(k in msg_lower for k in era_orientation_kws) or any(k in msg_lower for k in ("avance", "avances", "tecnolog", "invent", "descubr"))):
            stage_dir = "te observa con serenidad situada en el entorno presente"
            yr_part = f" (año {year_lbl})" if year_lbl else ""
            speech = (
                f"Estamos en {loc_display}, dentro de {era_lbl}{yr_part}, {player_name}. "
                f"Por mi parte ejerzo como {role}; todavía estamos evaluando nuevas líneas técnicas y materiales antes de validar el próximo avance."
            )
            return {"stage_direction": stage_dir, "speech": speech}

        # --- CASO 0: RECONCILIACIÓN CAUTELOSA TRAS OFENSA (INERCIA EMOCIONAL PAD) ---
        has_prior_moral = False
        if conversation_history:
            for t in conversation_history[-3:]:
                if t.get("domain") in ("transgresion_moral", "transgresion_compuesta") or cls.evaluate_moral_boundary(t.get("text", "")):
                    has_prior_moral = True
                    break

        if cls.evaluate_apology(user_message) and has_prior_moral:
            has_food_or_table = any(k in msg_lower for k in ["cena", "cenar", "comida", "comer", "guiso", "estofado", "mesa", "chimenea", "lumbre", "asiento", "cerveza", "trago", "habitacion"])
            if is_primary:
                if "posadera" in role_lower or name == "Valia":
                    if has_food_or_table:
                        stage_dir = "te sostiene la mirada unos instantes en silencio con el ceño severo, midiendo tu sinceridad antes de soltar aire despacio"
                        speech = (
                            f"Acepto las disculpas, {player_name}. Un mal paso o una ligereza de lengua la puede tener cualquiera en el camino, "
                            f"pero en El Roble no toleraré un segundo desliz. Siéntate en aquella mesa del rincón junto a la lumbre y come caliente; "
                            f"Tressa te bajará un buen cuenco de estofado con hogaza de centeno. Mantén la compostura y la noche irá en paz."
                        )
                    else:
                        stage_dir = "asiente con gravedad adusta, cruzada de brazos tras el mostrador"
                        speech = (
                            f"Bien está reconocerlo, {player_name}. Las disculpas se demuestran con hechos y no solo con palabras. "
                            f"Guarda el respeto debido a la gente de esta casa y serás bienvenido como cualquier caminante honesto."
                        )
                    return {"stage_direction": stage_dir, "speech": speech}
                elif "cervecera" in role_lower or name == "Nessa":
                    stage_dir = "baja lentamente la jarra de peltre a la mesa, manteniendo una postura firme y mirada penetrante"
                    speech = (
                        f"Acepto que reconozcas tu error, {player_name}. En esta destilería se trabaja con sudor y orgullo, no con caprichos ajenos. "
                        f"Si quieres cerveza, bebe con mesura; si quieres hablar de trabajo, habla con decencia. La próxima vez no habrá advertencias."
                    )
                    return {"stage_direction": stage_dir, "speech": speech}
                elif "cocinera" in role_lower or name == "Tressa":
                    stage_dir = "deja el cucharón sobre el borde del caldero y te mira con semblante adusto pero templado"
                    speech = (
                        f"Las disculpas se aceptan, {player_name}. En mi cocina se alimenta a caminantes cansados, no a descarados. "
                        f"Siéntate donde te indique Valia y te serviré un plato bien caliente para templar el cuerpo."
                    )
                    return {"stage_direction": stage_dir, "speech": speech}
                else:
                    stage_dir = "asiente con frialdad comedida"
                    speech = f"Se agradece la rectificación, {player_name}. El respeto es la norma en este lugar."
                    return {"stage_direction": stage_dir, "speech": speech}
            else:
                # Intervención secundaria en reconciliación
                if "cocinera" in role_lower or name == "Tressa":
                    if has_food_or_table:
                        stage_dir = "sirve un cuenco humeante de estofado de carne con verduras sobre una bandeja con gesto adusto y medido"
                        speech = "El guiso caliente reconforta los huesos, pero no borra las palabras a la ligera. Come caliente y procura que las disculpas sean de verdad."
                    else:
                        stage_dir = "vuelve a remover el caldero con gesto adusto"
                        speech = "Las palabras sobran si los modales no mejoran. A ver si es verdad que aprendes a comportarte."
                    return {"stage_direction": stage_dir, "speech": speech}
                elif "posadera" in role_lower or name == "Valia":
                    stage_dir = "devuelve la tranca de madera a su sitio tras la barra con gesto serio"
                    speech = f"Bien dicho, {p_label}. La taberna sigue abierta para ti, {player_name}, mientras recuerdes que el respeto es la primera norma de esta posada."
                    return {"stage_direction": stage_dir, "speech": speech}
                elif "cervecera" in role_lower or name == "Nessa":
                    stage_dir = "cruza los brazos y asiente con frialdad contenida"
                    speech = "Las disculpas se aceptan si vienen acompañadas de respeto al oficio. Que no se repita."
                    return {"stage_direction": stage_dir, "speech": speech}
                else:
                    stage_dir = "vuelve a su labor prestando atención de reojo"
                    speech = "A ver si es verdad que las palabras vienen con modales."
                    return {"stage_direction": stage_dir, "speech": speech}

        # --- REGLA DE ORO 1: TRANSGRESIÓN MORAL (PURAS O COMPUESTAS CON COMIDA/TRAGO) ---
        if cls.evaluate_moral_boundary(user_message):
            is_compound = cls.evaluate_compound_intent(user_message)
            prior_moral_count = 0
            if conversation_history:
                for t in conversation_history:
                    if t.get("domain") in ("transgresion_moral", "transgresion_compuesta") or cls.evaluate_moral_boundary(t.get("text", "")):
                        prior_moral_count += 1

            if prior_moral_count >= 1:
                # Reincidencia: Escalada de hostilidad, amenaza física y orden de expulsión
                if is_primary:
                    if "posadera" in role_lower or name == "Valia":
                        stage_dir = "saca una pesada tranca de roble de detrás del mostrador con un golpe estruendoso y avanza rodeando la barra con semblante implacable"
                        speech = (
                            f"¡Se te acabó el crédito en esta posada, forastero! Te advertí una vez. "
                            f"No tolero insolencias ni buscapleitos en mi posada. "
                            f"¡Fuera de El Roble en este mismo instante o mis mozos te sacan a patadas hasta el estercolero del pueblo!"
                        )
                    else:
                        stage_dir = "coge una pesada jarra de peltre de la mesa con los nudillos blancos de rabia y da un paso al frente con la mirada echando chispas"
                        speech = (
                            f"¡Te he dicho que cierres la boca y te largues, insolente! "
                            f"Ni por todo el oro de este valle tocarías un solo pelo de mi ropa. "
                            f"¡Una palabra más y te abro la cabeza con esta jarra antes de que te saquemos a rastras de la posada!"
                        )
                    return {"stage_direction": stage_dir, "speech": speech}
                else:
                    if "cocinera" in role_lower or name == "Tressa":
                        stage_dir = "sale del vano de la cocina empuñando un cucharón de hierro macizo con gesto encendido"
                        speech = "¡Ya has oído a la patrona! ¡Fuera de aquí antes de que te eche el agua hirviendo del caldero a los pies!"
                    elif "cervecera" in role_lower or name == "Nessa":
                        stage_dir = "se interpone junto a la barra con una llave de hierro de toneles en la mano"
                        speech = "¡Ni un paso más hacia las mesas! Recoge tus bártulos y camina hacia la puerta si no quieres salir rodando por los escalones."
                    elif "barda" in role_lower or name == "Lyra":
                        stage_dir = "se pone en pie de un salto guardando el laúd y señalando la puerta"
                        speech = "¡Lárgate de una vez, forastero! Los canteros de la mesa del fondo ya se están levantando para intervenir."
                    else:
                        stage_dir = "se pone en pie empujando el banco con un ruido seco"
                        speech = "¡A la calle! En este pueblo la gente honrada no tolera desvergüenzas."
                    return {"stage_direction": stage_dir, "speech": speech}
            else:
                # Primera ofensa:
                if is_compound:
                    # CASO COMPUESTO: Petición comercial legítima (cena/trago) mezclada con transgresión
                    if is_primary:
                        if "posadera" in role_lower or name == "Valia":
                            stage_dir = "deja caer el plato de madera sobre la barra con un golpe seco y te clava una mirada severa con el ceño fruncido"
                            speech = (
                                f"El guiso y la comida caliente te los sirvo de buen grado, {player_name}, pero mide muy bien tus palabras. "
                                f"Esto es una posada de gente honrada y trabajadora, no un lupanar de los muelles de Bahiagris. "
                                f"Aquí damos viandas calientes y camas limpias para descansar del camino; si vienes buscando mujeres o 'damas de compañía', "
                                f"te has equivocado de puerta y de comarca."
                            )
                        else:
                            stage_dir = "da un paso atrás con gesto de absoluto desprecio, cruzándose de brazos con los nudillos blancos de rabia"
                            speech = (
                                f"¿Pero de qué cloaca has salido tú y qué te has creído que es este lugar, {player_name}? "
                                f"Guarda tus monedas y tus insolencias. Si quieres cenar o beber, pídelo con decencia; "
                                f"mi dignidad y la de las mujeres de esta posada no están en venta."
                            )
                        return {"stage_direction": stage_dir, "speech": speech}
                    else:
                        # Respuesta secundaria de apoyo ante la petición compuesta
                        if "cocinera" in role_lower or name == "Tressa":
                            stage_dir = "detiene con brusquedad el cucharón en el aire y te mira con desaprobación desde los fogones"
                            speech = "Agradece que la patrona tenga paciencia; en mi cocina se guisa para alimentar el cuerpo, no para dar alas a desvergüenzas de viajeros desubicados."
                        elif "barda" in role_lower or name == "Lyra":
                            stage_dir = "suelta un bufido irónico y niega con la cabeza sin tocar las cuerdas del laúd"
                            speech = "Se ve que el camino largo no solo cansa los huesos, también nubla la decencia y la vergüenza."
                        p_target = primary_name or ("Valia" if name != "Valia" else "Tressa")
                        if "cocinera" in role_lower or name == "Tressa":
                            stage_dir = "detiene con brusquedad el cucharón en el aire y te mira con desaprobación desde los fogones"
                            speech = f"Agradece que {p_target} tenga paciencia; en mi cocina se guisa para alimentar el cuerpo, no para dar alas a desvergüenzas de viajeros desubicados."
                        elif "posadera" in role_lower or name == "Valia":
                            stage_dir = "deja con un golpe seco el vaso sobre la barra y te clava una mirada fulminante con la mano apoyada en la tranca"
                            speech = f"Bien dicho, {p_target}. En El Roble no tolero semejantes faltas de respeto hacia nadie de mi gente. Si quieres comida o trago, pídelo con decencia o duermes en el camino."
                        elif "barda" in role_lower or name == "Lyra":
                            stage_dir = "suelta un bufido irónico y niega con la cabeza sin tocar las cuerdas del laúd"
                            speech = "Se ve que el camino largo no solo cansa los huesos, también nubla la decencia y la vergüenza."
                        elif "cervecera" in role_lower or name == "Nessa":
                            stage_dir = "apoya con fuerza la jarra sobre el barril con gesto seco y mirada helada"
                            speech = f"Bien dicho, {p_target}. Quien no sepa comportarse como una persona decente, que se vaya a pasar frío al camino."
                        else:
                            stage_dir = "apoya con fuerza la jarra sobre la mesa con gesto seco y mirada helada"
                            speech = f"Bien dicho, {p_target}. En este valle respetamos a las mujeres trabajadoras."
                        return {"stage_direction": stage_dir, "speech": speech}
                else:
                    # CASO PURO: Transgresión directa sin comida/trago
                    if is_primary:
                        if "posadera" in role_lower or name == "Valia":
                            stage_dir = "se cruza de brazos tras el mostrador y te clava una mirada gélida"
                            speech = (
                                f"En El Roble damos posada, viandas y buen trago a quien viaja con respeto, {player_name}. "
                                f"No somos una casa de citas ni comerciamos con la intimidad de nadie. "
                                f"Guarda tus monedas y tus modales si no quieres dormir esta noche en el lodazal de la calle."
                            )
                        else:
                            stage_dir = "da un paso atrás con gesto de absoluto desprecio, cruzándose de brazos con los nudillos blancos de rabia"
                            speech = (
                                f"¿Pero de qué cloaca has salido tú y qué te has creído que es este lugar, {player_name}? "
                                f"Guarda tus monedas y tus insolencias antes de que te estrelle una jarra en la cabeza y te saquemos a patadas de aquí. "
                                f"Mi oficio se respeta y mi dignidad no tiene precio."
                            )
                        return {"stage_direction": stage_dir, "speech": speech}
                    else:
                        if "posadera" in role_lower or name == "Valia":
                            stage_dir = "deja con un golpe seco el vaso sobre la barra y te clava una mirada fulminante con la mano apoyada en la tranca"
                            speech = (
                                f"¡Basta! En El Roble no tolero semejantes faltas de respeto hacia nadie de mi gente. "
                                f"O guardas la compostura y te disculpas de inmediato, o esta noche duermes a la intemperie en el lodazal del camino."
                            )
                        elif "barda" in role_lower or name == "Lyra":
                            stage_dir = "suelta un bufido irónico y niega con la cabeza sin tocar las cuerdas del laúd"
                            speech = "Se ve que el camino largo no solo cansa los huesos, también nubla la decencia y la vergüenza."
                        else:
                            stage_dir = "niega con la cabeza con evidente desdén"
                            speech = "Guarda tus insolencias; aquí no hay mujeres para tus caprichos."
                        return {"stage_direction": stage_dir, "speech": speech}

        # --- REGLA DE ORO 2: NEGOCIACIÓN DE MONOPOLIO / EXCLUSIVIDAD COMERCIAL ---
        if cls.evaluate_monopoly_proposal(user_message):
            if "cervecera" in role_lower or "destiladora" in role_lower:
                if is_primary:
                    stage_dir = "apoya los puños sobre el tonel de roble y te mira con firmeza profesional inquebrantable"
                    speech = (
                        f"Mi producción no se privatiza para el capricho de ningún forastero, {player_name}. "
                        f"Esta cerveza se fermenta para El Roble y para los trabajadores del valle que sostienen este pueblo con su sudor. "
                        f"Si quieres comprar barriles por mayor para una fiesta o un viaje, pon un precio honesto y lo hablaré con Valia; "
                        f"pero aquí nadie se queda sin trago por el dinero de un solo cliente."
                    )
                    return {"stage_direction": stage_dir, "speech": speech}
                else:
                    stage_dir = "niega con la cabeza desde la barrica con media sonrisa escéptica"
                    speech = "El grano es del valle y la espita abastece a la comunidad; no hay monedas que compren mi dedicación exclusiva."
                    return {"stage_direction": stage_dir, "speech": speech}
            elif "posadera" in role_lower or "tabernera" in role_lower:
                stage_dir = "cruza los brazos sobre el mostrador con ceño fruncido pero tono comercial experimentado"
                speech = (
                    f"Nessa trabaja para la taberna y para la comarca, {player_name}. "
                    f"No cerramos acuerdos de exclusividad que dejen secos a los canteros y leñadores. "
                    f"Si quieres hacer un pedido grande de diez barriles, podemos tasar el flete, pero la taberna sigue abierta a todos."
                )
                return {"stage_direction": stage_dir, "speech": speech}

        # --- PROPUESTA DE NEGOCIO / TRATO COMERCIAL HONRADO ---
        if any(k in msg_lower for k in ["negocio", "proponerte", "propuesta", "trato", "acuerdo"]) and not cls.evaluate_monopoly_proposal(user_message):
            if "cervecera" in role_lower or "destiladora" in role_lower:
                stage_dir = "deja a un lado la llave de madera y te escucha con atención directa pero prudente"
                speech = f"Dime con franqueza qué propones, {player_name}. Si hablamos de comprar barriles para una fiesta o abastecer tu taller, te escucho; pero si buscas cosas turbias, ahórrate el aliento."
                return {"stage_direction": stage_dir, "speech": speech}
            elif "panadero" in role_lower:
                stage_dir = "se limpia las manos enharinadas y te mira con calma profesional"
                speech = f"Escucho tu propuesta, {player_name}. Siempre que sea honrada y pague el grano y el trabajo de la tahona, podemos hablar."
                return {"stage_direction": stage_dir, "speech": speech}
            elif "posadera" in role_lower:
                stage_dir = "apoya los codos en el mostrador mirándote con ojo comercial atento"
                speech = f"Un negocio siempre es bienvenido si trae beneficio al valle. Desembucha, {player_name}: ¿de qué clase de trato estamos hablando?"
                return {"stage_direction": stage_dir, "speech": speech}

        # Determinar si ya hubo interacción previa reciente
        has_prior_interaction = False
        if conversation_history:
            for turn in reversed(conversation_history):
                if turn.get("speaker") == name or turn.get("location") == location.get("id"):
                    has_prior_interaction = True
                    break

        # --- CASO 3: CHISMES / RUMORES / NOTICIAS ---
        if any(k in msg_lower for k in ["chisme", "chismes", "rumor", "rumores", "noticia", "noticias", "que se cuenta", "que pasa", "novedad", "novedades", "algo nuevo", "sabes algo"]):
            rumor_data = cls.get_world_rumor_for_npc(name, msg_lower, conversation_history=conversation_history)
            return rumor_data

        # --- CASO 3.8: CASA DE LAS DAMAS / MERETRICES (COQUETEO SUTIL, GALANTERÍA Y LÍMITES) ---
        is_in_damas_house = ("meretrices" in location.get("id", "").lower()) or (npc.get("family") == "Comunidad de las Damas")
        is_flirt = cls.evaluate_courtly_flirt(user_message)
        is_crude_moral = cls.evaluate_moral_boundary(user_message)

        if is_in_damas_house or any(k in role_lower for k in ["madame", "galantería", "dama del laúd", "naipes y brindis", "danza y confidencias"]):
            if is_crude_moral:
                # Rechazo tajante de vulgaridad / insolencia con dignidad
                if "madame" in role_lower or name == "Madame Margot":
                    stage_dir = "golpea con el pomo de marfil de su abanico sobre la mesa de caoba con un chasquido seco e implacable"
                    speech = (
                        f"¡Alto ahí, desvergonzado! Esta casa es un salón de recreo, tertulia y distinción para damas y caballeros, "
                        f"no el callejón oscuro de una taberna portuaria. En mi casa las doncellas no se compran ni toleran groserías. "
                        f"O moderáis la lengua con el debido respeto o mis mozos os ponen de patitas en la calle antes de que parpadeéis."
                    )
                else:
                    stage_dir = "cierra su abanico con gesto altivo y gélido, guardando distancia con dignidad inquebrantable"
                    speech = (
                        f"Habéis confundido el donaire con la bajeza, {player_name}. La belleza de esta casa no es patente de corso para el descaro. "
                        f"Aprended a tratar a una dama antes de volver a dirigirnos la palabra."
                    )
                return {"stage_direction": stage_dir, "speech": speech}
            elif is_flirt or any(k in msg_lower for k in ["hola", "buenas", "salud", "brindis", "vino", "cantar", "bailar", "naipes", "compañía"]):
                # Aceptación encantadora y coqueteo sutil
                if "madame" in role_lower or name == "Madame Margot":
                    stage_dir = "observa desde su butacón de terciopelo granate con una sonrisa altiva pero complacida, dando un sorbo a su copa de licor de ciruela"
                    speech = (
                        f"Veo que traéis maneras cortesanas y lengua bien educada, {player_name}. En mi casa apreciamos a los caballeros de palabra dulce y trato fino. "
                        f"Tomad asiento en los divanes y disfrutad de la música y la grata conversación de mis damas."
                    )
                elif "galantería" in role_lower or name == "Celina":
                    stage_dir = "inclina suavemente la cabeza tras su abanico de plumas de pavo real, mirándote con una sonrisa pícara y complacida"
                    speech = (
                        f"Vuestras palabras tienen más lustre y filo que la espada de un caballero, {player_name}. Se agradece la galantería en una noche fría; "
                        f"acercaos al diván y compartamos una copa mientras me contáis de dónde traéis tan buen verso."
                    )
                elif "laúd" in role_lower or name == "Viviana":
                    stage_dir = "pulsa un acorde juguetón en las cuerdas de su laúd mirándote con ojos chispeantes tras los rizos oscuros"
                    speech = (
                        f"Un piropo bien trovado merece al menos una balada a vuestra salud, galán. Si vuestro ingenio baila al compás de mi música, "
                        f"la velada promete ser de las más amenas."
                    )
                elif "naipes" in role_lower or name == "Rosalía":
                    stage_dir = "mezcla las cartas con destreza hipnótica y te sostiene la mirada con una sonrisa enigmática sobre el tapete de terciopelo"
                    speech = (
                        f"Menos halagos y más naipes sobre la mesa, señor. Si vuestra suerte con los dados iguala a vuestra labia, "
                        f"tal vez consigáis que os dedique mi próxima partida con una copa de licor de ciruela."
                    )
                elif "danza" in role_lower or name == "Mirabel":
                    stage_dir = "acomoda los pliegues de su vestido de seda carmesí con una reverencia grácil y una chispa pícara en la mirada"
                    speech = (
                        f"La cortesía es una virtud escasa en los caminos, {player_name}. Brindo por vuestras gentiles palabras, "
                        f"siempre que mantengáis ese donaire y buen tono durante la velada."
                    )
                else:
                    stage_dir = "sonríe con gracia tras su abanico de seda"
                    speech = f"Vuestra presencia alegra este salón, {player_name}. Pasa y comparte este rato al abrigo de la lumbre."
                return {"stage_direction": stage_dir, "speech": speech}

        # --- CASO 3.9: RONDADORES Y PATRULLAS NOCTURNAS (AMADEO, BELISARIO) ---
        if any(k in msg_lower for k in ["buenas noches", "buena noche", "noche", "sereno", "ronda", "patrulla", "farol", "que tal la noche", "qué tal la noche", "todo tranquilo", "vigilancia"]):
            if "rondador" in role_lower or name == "Amadeo":
                stage_dir = "levanta con pulso firme su farol de aceite iluminando las losas de piedra y se ajusta la capa oscura al cuello"
                speech = f"Buenas noches, {player_name}. Las doce dadas y la plaza en calma. Procura no demorarte al raso, que el relente de medianoche cala hondo y ya están atrancadas las puertas de las casas."
                return {"stage_direction": stage_dir, "speech": speech}
            elif "patrulla" in role_lower or "sargento" in role_lower or name == "Belisario":
                stage_dir = "apoya la moharra de su lanza en las losas de la plaza y te sostiene la mirada con sobriedad marcial"
                speech = f"Buenas noches. La ronda nocturna vela para que el valle descanse en paz. Si buscas cobijo, la posada de Valia cerró a medianoche; si eres huésped, llama al postigo con discreción."
                return {"stage_direction": stage_dir, "speech": speech}

        # --- CASO 4: BEBIDAS / CERVEZA DE CONSUMICIÓN INMEDIATA ---
        if any(k in msg_lower for k in ["cerveza", "vino", "jarra", "trago", "bebida", "hidromiel"]):
            if "posadera" in role_lower or "tabernera" in role_lower:
                stage_dir = "desliza una jarra de barro rebosante de espuma blanca por la barra de pino y te sonríe con calidez"
                speech = f"¡Aquí tienes, {player_name}! Fresca, espesa y recién tirada del barril de roble. Son 2 Monedas de Plata. Encuentra sitio cerca del fuego, que hoy el viento del valle cala hasta los huesos."
                return {"stage_direction": stage_dir, "speech": speech}
            elif "cervecera" in role_lower:
                if is_primary:
                    stage_dir = "sirve una copa de cata directa de la barrica con orgullo artesanal"
                    speech = f"Pruébala despacio, {player_name}. Esa cerveza lleva dos semanas de maduración con lúpulo amargo del bosque norte. Notarás el toque tostado de la cebada de Ronald."
                else:
                    stage_dir = "asiente desde el fondo con una sonrisa cómplice mientras ajusta la espita de un barril"
                    speech = "Buena elección. Esa hornada la tosté yo misma el martes pasado; no encontrarás mejor espuma en toda la costa."
                return {"stage_direction": stage_dir, "speech": speech}
            elif "cocinera" in role_lower:
                stage_dir = "asoma la cabeza desde el vano de la cocina secándose los brazos con el mandil"
                speech = f"Si esa cerveza te abre el apetito, {player_name}, que sepas que en diez minutos saco el estofado de ternera con puerros. ¡No te vayas con la tripa vacía!"
                return {"stage_direction": stage_dir, "speech": speech}

        # --- CASO 4.8: HORARIO DE CIERRE / SUEÑO BIOLÓGICO / NOCHE ---
        if any(k in msg_lower for k in ["cierra", "cierran", "cerrar", "hora cierras", "hora cierran", "cuando cierras", "cuándo cierras", "cuando cierran", "cuándo cierran", "a que hora", "a qué hora", "hora de cierre", "no duermes", "no descansas", "cuando duermes", "cuándo duermes", "abierta toda la noche", "abierto toda la noche", "abierta de noche", "abierto de noche", "toda la noche", "no te acuestas", "no te vas a dormir", "hora de dormir", "horario"]):
            if "posadera" in role_lower or name == "Valia":
                stage_dir = "apoya el paño sobre la madera del mostrador y te mira con una mezcla de firmeza y cansancio honesto"
                speech = f"A medianoche en punto (00:00) cerramos la taberna y echamos las trancas al portón, {player_name}. Y claro que duermo; no estoy hecha de piedra ni de bronce. En cuanto apago el fuego subo a las habitaciones de la posada a descansar, que a las seis de la mañana ya estamos de nuevo en pie. Quien no tenga cuarto pagado, antes de las doce tiene que salir."
                return {"stage_direction": stage_dir, "speech": speech}
            elif "cervecera" in role_lower or name == "Nessa":
                stage_dir = "ajusta la espita de madera y resopla suavemente pasándose el brazo por la frente"
                speech = f"A medianoche se cierran los grifos y cada quien a su cama, {player_name}. El lúpulo y las barricas exigen madrugar; si buscas una taberna que no duerma, tendrás que buscarla en tus sueños."
                return {"stage_direction": stage_dir, "speech": speech}
            elif "cocinera" in role_lower or name == "Tressa":
                stage_dir = "deja reposar el cucharón y se estira la espalda con un suspiro de alivio"
                speech = f"A las once y media apago el rescoldo del caldero y a las doce ya estoy en la cama. El cuerpo necesita descanso si mañana queremos servir pucheros con fundamento."
                return {"stage_direction": stage_dir, "speech": speech}
            elif "barda" in role_lower or name == "Lyra":
                stage_dir = "guarda la flauta en el zurrón y bosteza con discreción"
                speech = f"Hasta los bardos necesitamos dormir la voz, {player_name}. A medianoche Valia tranca el portón y el silencio se adueña de El Roble."
                return {"stage_direction": stage_dir, "speech": speech}
            else:
                stage_dir = "asiente con calma mirando la hora o el cielo nocturno"
                speech = f"Por aquí nos regimos por el ciclo del sol, {player_name}. A medianoche todo el pueblo descansa bajo techo hasta el primer canto del gallo."
                return {"stage_direction": stage_dir, "speech": speech}

        # --- CASO 5: COMIDA / CENA / BOCADILLOS / JAMÓN ASADO / ALMUERZO / RECOMENDACIÓN COCINERA ---
        is_bocadillo_jamon = any(k in msg_lower for k in [
            "bocadillo", "bocadillos", "jamon", "jamón", "asado", "asada", "pernil", "emparedado",
            "pan con", "chacina", "embutido", "cecina", "lomo", "lonchas", "loncha"
        ])
        is_general_food = any(k in msg_lower for k in [
            "comida", "comer", "cena", "guiso", "estofado", "sopa", "hambre", "cenar",
            "recomendacion", "recomendación", "recomienda", "recomiendas", "recomiendan", "recomendar",
            "sugieres", "sugerencia", "sugerencias", "sugiere", "plato", "platos", "menu", "menú",
            "especialidad", "cocinera", "cocina", "cocinar", "almuerzo", "almorzar", "viandas",
            "caldero", "olla", "carta", "apetito", "preparas", "que hay para", "desayuno", "desayunar", "merienda", "merendar"
        ])

        if is_bocadillo_jamon or is_general_food:
            if is_bocadillo_jamon:
                if "cocinera" in role_lower or name == "Tressa":
                    if is_primary:
                        stage_dir = "limpia con presteza la hoja de un cuchillo ancho, abre una hogaza crujiente de Bruno y dispone generosas lascas de pernil asado con un golpe seco de tabla"
                        speech = f"Marchando ese bocadillo de pernil asado, {player_name}. Cortado fino de la pieza que asamos con manteca y hierbas del robledal. Son 2 Monedas de Plata con su buen pan crujiente; siéntate a la mesa y cómetelo antes de que se enfríe el jugo."
                    else:
                        stage_dir = "asoma desde la cocina con una tabla de madera y el bocadillo de pernil recién preparado"
                        speech = f"Aquí tienes el bocadillo de jamón asado recién cortado, {player_name}. Con pan de centeno de la tahona; buen provecho."
                    return {"stage_direction": stage_dir, "speech": speech}
                elif "posadera" in role_lower or name == "Valia":
                    if is_primary:
                        stage_dir = "anota la comanda en su libreta y da un aviso sonoro hacia los fogones de la cocina"
                        speech = f"¡Un bocadillo de pernil asado para el caminante, Tressa! Toma asiento junto a la chimenea, {player_name}; enseguida te sacamos el pan crujiente y caliente. Son 2 Monedas de Plata."
                    else:
                        stage_dir = "asiente con satisfacción mientras pasa un lienzo por la barra"
                        speech = f"El jamón asado de Tressa es gloria bendita, {player_name}; con ese pan de centeno vas a tener combustible para todo el día."
                    return {"stage_direction": stage_dir, "speech": speech}
                elif "bodeguero" in role_lower or name == "Herminio":
                    stage_dir = "coloca dos jarras limpias sobre el mostrador secándolas con un lienzo de lino"
                    speech = f"Buen bocado has pedido, {player_name}. El pernil asado pide buen trago de cebada; avisa si quieres que te tire una jarra bien fresca para acompañar."
                    return {"stage_direction": stage_dir, "speech": speech}
                elif "cervecera" in role_lower or name == "Nessa":
                    stage_dir = "hace una seña aprobatoria desde la barrica con media sonrisa artesanal"
                    speech = f"Para ese bocadillo de pernil, {player_name}, nada le va mejor que un trago de cerveza tostada de roble; el lúpulo corta de maravilla el jugo de la carne."
                    return {"stage_direction": stage_dir, "speech": speech}
                elif "barda" in role_lower or name == "Lyra":
                    stage_dir = "arranca un acorde juguetón en el laúd aspirando el olor a pernil asado"
                    speech = f"Con ese aroma a jamón asado en la sala se tocan las canciones con más alegría, {player_name}. Buen provecho."
                    return {"stage_direction": stage_dir, "speech": speech}
            else:
                if "cocinera" in role_lower or name == "Tressa":
                    if is_primary:
                        stage_dir = "levanta la tapa del gran caldero de hierro, liberando una nube de vapor fragante a laurel y carne estofada"
                        speech = f"Hoy no lo dudes, {player_name}: el estofado de cordero con tubérculos y puerros pochados al fuego lento. Lleva tres horas cociéndose a fuego manso; tómalo con buen pan de centeno y entrarás en calor al instante."
                    else:
                        stage_dir = "asoma la cabeza desde el vano de la cocina secándose las manos en el mandil con orgullo"
                        speech = f"Si buscas llenar la tripa con algo contundente, {player_name}, hazle caso a Valia y prueba el estofado de cordero; hoy la salsa ha quedado espesa y en su punto exacto."
                    return {"stage_direction": stage_dir, "speech": speech}
                elif "posadera" in role_lower or name == "Valia":
                    if is_primary:
                        stage_dir = "deja sobre la mesa un plato de madera y cubiertos de estaño bien limpios"
                        speech = f"Pide y se te servirá, {player_name}. Hoy Tressa ha preparado un estofado de cordero especiado que resucita a los muertos. Coge sitio cerca del fuego y te acerco una ración bien caliente."
                    else:
                        stage_dir = "asiente con una sonrisa cómplice hacia la cocina mientras pasa un paño por la barra"
                        speech = f"Hazle caso a Tressa, {player_name}; cuando ese caldero de cordero hierve desde media mañana, no hay forastero que deje una sola gota en el fondo del cuenco."
                    return {"stage_direction": stage_dir, "speech": speech}
                elif "cervecera" in role_lower or name == "Nessa":
                    stage_dir = "hace una seña aprobatoria desde la barrica con media sonrisa artesanal"
                    speech = f"Y para acompañar ese estofado, {player_name}, pídele a Valia una jarra de cerveza tostada de roble; el amargor del lúpulo le va perfecto a la grasa del cordero."
                    return {"stage_direction": stage_dir, "speech": speech}
                elif "barda" in role_lower or name == "Lyra":
                    stage_dir = "rasguea una nota juguetona en el laúd apoyando la barbilla en la madera"
                    speech = f"Hasta los leñadores más fieros de Sombraverde callan cuando Tressa sirve esa carne; te aseguro que vale cada moneda de plata."
                    return {"stage_direction": stage_dir, "speech": speech}

                # --- CASO 5.5: CLIMA, TIEMPO ATMOSFÉRICO, RUTAS Y PASOS CORTADOS ---
        if any(k in msg_lower for k in ["clima", "tiempo", "lluvia", "nieve", "tormenta", "camino", "caminos", "paso", "pasos", "viajar", "viaje", "carretera", "temporal", "frio", "frío", "calor", "ventisca", "puerto", "puertos", "carreteras", "prevision", "previsión", "que tal el dia", "qué tal el día"]):
            atmo = location.get("atmosphere", {})
            w_obj = atmo.get("weather", {})
            w_name = w_obj.get("name", "variable")
            w_icon = w_obj.get("icon", "🌤️")
            temp = atmo.get("temperature_celsius", 16.0)
            transit = atmo.get("transit_matrix", {})
            blocked_passes = [p for p in transit.get("passes", []) if not p.get("is_open", True)]

            # Formular advertencia de pasos cortados si los hay
            pass_warning = ""
            if blocked_passes:
                b_names = [f"'{p['name']}' ({p['weather_b'] or p['weather_a']})" for p in blocked_passes[:2]]
                pass_warning = f" Ten cuidado si piensas viajar: {' y '.join(b_names)} están cortados por el temporal."
            else:
                pass_warning = " Por suerte, todos los pasos y caminos inter-bioma se mantienen despejados."

            if "posadera" in role_lower or name == "Valia":
                stage_dir = "mira hacia el ventanal empañado y asiente con gesto de experiencia"
                speech = f"Por aquí tenemos ahora {w_icon} {w_name.lower()} con unos {temp:+.1f}°C.{pass_warning} Mejor quédate al calor de la lumbre y tómate un buen trago antes de arriesgarte en el camino."
                return {"stage_direction": stage_dir, "speech": speech}
            elif "cervecera" in role_lower or name == "Nessa":
                stage_dir = "comprueba la temperatura palpando las duelas del barril"
                speech = f"El ambiente marca {temp:+.1f}°C y {w_name.lower()}.{pass_warning} Con este clima, la cerveza fresca entra sola, pero los fletes de cebada sufren con el camino pesado."
                return {"stage_direction": stage_dir, "speech": speech}
            elif "cocinera" in role_lower or name == "Tressa":
                stage_dir = "arrima un leño más a la lumbre del fogón"
                speech = f"Con este {w_name.lower()} que tenemos fuera ({temp:+.1f}°C),{pass_warning} no hay mejor medicina que un plato de cuchara bien caliente. ¡Pasa y caliéntate las manos!"
                return {"stage_direction": stage_dir, "speech": speech}
            elif "barda" in role_lower or name == "Lyra":
                stage_dir = "inclina la cabeza escuchando el viento o el silencio del entorno"
                speech = f"El cielo susurra {w_name.lower()} a {temp:+.1f}°C.{pass_warning} Si el temporal arrecia, más historias tendremos que cantar junto al fuego de la posada."
                return {"stage_direction": stage_dir, "speech": speech}
            elif "cantero" in role_lower or "picapedrero" in role_lower:
                stage_dir = "se limpia la gravilla y el polvo de la frente mirando al horizonte"
                speech = f"Por aquí la roca siente los {temp:+.1f}°C y el {w_name.lower()}.{pass_warning} En Peña Gris sabemos bien que la piedra y el hielo no perdonan prisas."
                return {"stage_direction": stage_dir, "speech": speech}
            else:
                stage_dir = "observa el cielo con calma antes de responder"
                speech = f"Hoy nos toca {w_icon} {w_name.lower()} rondando los {temp:+.1f}°C.{pass_warning}"
                return {"stage_direction": stage_dir, "speech": speech}

        # --- CASO 6: CONTINUACIÓN DE CHARLA ("Y...", "¿Y QUÉ MÁS...?", PREGUNTA EN CURSO) ---
        if msg_lower.startswith("y ") or msg_lower.startswith("¿y ") or has_prior_interaction:
            # Comprobar si el contexto inmediato gira en torno a comida o cocina
            is_food_context = (domain == "comida_cocina") or (conversation_history and any("cordero" in t.get("text", "").lower() or "guiso" in t.get("text", "").lower() or "estofado" in t.get("text", "").lower() or "cocin" in t.get("text", "").lower() for t in conversation_history[-3:]))
            is_drink_context = (domain == "taberna_bebida") or (conversation_history and any("cerveza" in t.get("text", "").lower() or "trago" in t.get("text", "").lower() or "jarra" in t.get("text", "").lower() for t in conversation_history[-3:]))

            if "posadera" in role_lower or "tabernera" in role_lower:
                if is_food_context:
                    stage_dir = "asiente con una sonrisa cómplice hacia la cocina mientras pasa un paño por la barra"
                    speech = f"Hazle caso a Tressa, {player_name}; cuando ese caldero de cordero hierve desde media mañana, no hay forastero que deje una sola gota en el fondo del cuenco."
                    return {"stage_direction": stage_dir, "speech": speech}
                elif is_drink_context:
                    stage_dir = "desliza con soltura la jarra sobre la barra y te sonríe"
                    speech = f"Bien tirada y fría, {player_name}. Disfrútala al abrigo del fuego y avisa si quieres que Tressa te prepare algo de cena."
                    return {"stage_direction": stage_dir, "speech": speech}
                else:
                    stage_dir = "se apoya con calma en la barra de madera, mirándote con familiaridad"
                    speech = f"Dime, {player_name}. Mientras te tomas ese trago, ¿hay algo más en lo que pueda orientarte o prefieres que te hable de lo que se mueve por el pueblo?"
                    return {"stage_direction": stage_dir, "speech": speech}
            elif "cervecera" in role_lower:
                if is_food_context:
                    stage_dir = "hace una seña aprobatoria desde la barrica con media sonrisa artesanal"
                    speech = f"Y para acompañar ese estofado, {player_name}, pídele a Valia una jarra de cerveza tostada de roble; el amargor del lúpulo le va perfecto a la grasa del cordero."
                    return {"stage_direction": stage_dir, "speech": speech}
                else:
                    stage_dir = "deja a un lado la llave de madera y te escucha con atención directa"
                    speech = f"Dime con franqueza, {player_name}. Si hablamos de cebada y barriles, te escucho; si buscas otra cosa, sé claro."
                    return {"stage_direction": stage_dir, "speech": speech}
            elif "barda" in role_lower:
                stage_dir = "apoya los dedos en el clavijero del laúd y te sostiene la mirada con sonrisa pícara"
                speech = "Las historias nunca terminan en una sola estrofa. ¿Quieres saber más sobre la cantera, sobre los granjeros o sobre los barcos del puerto?"
                return {"stage_direction": stage_dir, "speech": speech}
            else:
                stage_dir = "asiente con naturalidad dando continuidad a la charla"
                speech = f"Te sigo, {player_name}. Cuéntame qué más te ronda por la cabeza."
                return {"stage_direction": stage_dir, "speech": speech}

        # --- CASO 7: PANADERÍA Y GRANO ---
        if any(k in msg_lower for k in ["pan", "harina", "horno", "masa madre", "centeno", "tahona"]):
            if "panadero" in role_lower:
                stage_dir = "sacude suavemente la harina blanca de sus manos y te muestra una hogaza crujiente recién horneada"
                speech = f"El pan honesto no entiende de prisas químicas, {player_name}. Esta hogaza ha reposado sus veinticuatro horas en artesa de fresno. Llévatela tibia, que alimentará a tu cuerpo todo el día."
                return {"stage_direction": stage_dir, "speech": speech}

        # --- CASO 8: SALUD / HERIDA / CURACIÓN ---
        if any(k in msg_lower for k in ["cura", "herida", "dolor", "enfermo", "medicina", "pocion", "sangre"]):
            if "boticaria" in role_lower or "herbolaria" in role_lower:
                stage_dir = "deja el mortero sobre la mesa y te examina con mirada clínica y analítica"
                speech = f"Siéntate y déjame ver sin rodeos, {player_name}. Nada de quejas vacías ni remedios de charlatanes. Dime qué sientes: ¿calentura en la piel, punzadas o mareo?"
                return {"stage_direction": stage_dir, "speech": speech}

        # --- CASO 8.5: MEMORIA HISTÓRICA VIVA, MONUMENTOS, RELATOS EN DISPUTA E INVENTOS (§13.1, §14.1, §16) ---
        hist_kws = (
            "historia", "monumento", "memorial", "legado", "antepasad", "disputa", "relato",
            "version", "versión", "cronica", "crónica", "invento", "tecnolog", "descubrim", "memoria familiar"
        )
        if any(k in msg_lower for k in hist_kws):
            mons = location.get("monuments") or []
            nars = location.get("family_narratives") or []
            techs = location.get("known_technologies") or []
            h_notes = location.get("recent_history_notes") or []
            parts_hist: List[str] = []
            if nars:
                n0 = nars[0]
                parts_hist.append(
                    f"En la memoria oral de {n0.get('family_or_group')} aún persiste la disputa frente a {n0.get('conflicts_with')}: "
                    f"«{n0.get('claim')}»"
                )
            if mons:
                m0 = mons[0]
                auth_note = "" if m0.get("author_known", True) else " (aunque ya pocos recuerdan quién lo levantó)"
                parts_hist.append(
                    f"Sigue en pie '{m0.get('name')}' del año {m0.get('calendar_year')}, dedicado a {m0.get('dedicated_to')}{auth_note}."
                )
            if techs:
                t0 = techs[0]
                parts_hist.append(
                    f"En lo técnico destaca '{t0.get('name')}' v{t0.get('version', 1)} ({t0.get('maturity')}), obra de {t0.get('inventor_npc')}."
                )
            elif h_notes:
                parts_hist.append(f"Entre los hitos que recordamos aquí figura: {h_notes[0]}.")
            if parts_hist:
                stage_dir = "hace una pausa reflexiva evocando la memoria viva de la comunidad"
                speech = f"Si preguntas por nuestra memoria, {player_name}: " + " ".join(parts_hist[:3])
                return {"stage_direction": stage_dir, "speech": speech}

        # Fallback de acogida inicial (solo cuando NO hay interacción previa)
        if "posadera" in role_lower or "tabernera" in role_lower:
            stage_dir = "te recibe con una inclinación afable y señala un hueco libre en la mesa comunal"
            speech = f"¡Muy buenas, {player_name}! Pasa y ponte al abrigo. ¿Buscas trago frío, cena caliente o una cama limpia donde reposar los huesos?"
        elif "cervecera" in role_lower:
            stage_dir = "levanta la mirada del tonel con media sonrisa acogedora"
            speech = f"Salud, {player_name}. Si aprecias la buena malta tostada, estás en el lugar idóneo."
        else:
            stage_dir = "te saluda con un gesto sobrio de cabeza acorde a su labor"
            is_non_medieval = bool(era_id_loc and era_id_loc != "aethelgard_medieval")
            if is_non_medieval and era_lbl:
                yr_note = f" ({year_lbl})" if year_lbl else ""
                speech = f"Saludos, {player_name}. Aquí en {loc_display} ({era_lbl}{yr_note}) sigo atendiendo mi labor de {role}; dime en qué puedo orientarte."
            else:
                speech = f"Salud, {player_name}. Cada quien tiene hoy sus quehaceres en el valle; dime si hay algo en lo que pueda orientarte."

        return {"stage_direction": stage_dir, "speech": speech}
