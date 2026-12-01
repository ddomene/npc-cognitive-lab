"""
Módulo de Arquetipos y Población de NPCs para el Laboratorio Cognitivo v5.
Crea perfiles heterogéneos y multidimensionales: Guy, Bruno, Marta y Julian,
con hojas de personaje completas, psique profunda, emociones PAD, red relacional,
inventario tangible, afordancias, auto-currículo (HTN), teoría de la mente e instituciones.
"""
from core.character_sheet import (
    CharacterSheet, FixedIdentity, ProceduralSkill, SocialDossier
)
from core.emotions import PADCoordinates
from core.psyche import PsycheProfile, PhobiaTrigger
from core.spatial_affordances import PhysicalItem

def create_guy_archetype() -> CharacterSheet:
    identity = FixedIdentity(
        name="Guy",
        age=32,
        gender="Masculino",
        cognitive_style="Curioso, empático, soñador; susceptible a la maravilla y al anhelo de libertad",
        core_values=["Amistad incondicional", "Paz comunitaria", "Autenticidad vital", "Bondad activa"]
    )
    psyche = PsycheProfile(
        dreams_and_hopes=[
            "Conocer a una chica especial con gafas de sol que tararee su canción favorita",
            "Tener una casa propia junto al mar donde el café no sea siempre tibio y aguado",
            "Descubrir qué hay más allá del horizonte marítimo de Free City"
        ],
        rational_fears=[
            "Que en uno de los atracos diarios al banco disparen por error a Buddy",
            "Pasar toda su existencia detrás de la ventanilla 3 sin saber si el mundo exterior es real",
            "Perder la capacidad de sonreír por la monotonía del trabajo"
        ],
        irrational_phobias=[
            PhobiaTrigger(
                name="Sonido metálico de anilla de granada",
                keywords=["anilla", "granada", "tic tac", "explosivo"],
                reaction_narrative="Se cubre las orejas con fuerza, tiembla descontroladamente y cierra los ojos rezando en silencio",
                intensity=0.85
            )
        ],
        passions=["Café con dos de azúcar", "Sonreír a los vecinos", "La canción 'Fantasy'", "Gafas de sol de montura negra"],
        aversiones=["El café negro sin azúcar", "La violencia gratuita entre jugadores", "Los lunes lluviosos"],
        existential_longing="Saber si sus pensamientos y deseos le pertenecen a él o fueron escritos por alguien más"
    )
    pad = PADCoordinates(pleasure=0.10, arousal=0.20, dominance=-0.60)
    sheet = CharacterSheet(identity, initial_role="Cajero Bancario", psyche=psyche, initial_pad=pad)

    # 1. Inventario tangible
    sheet.inventory.free_bucks = 15.0
    sheet.inventory.add_item(PhysicalItem(
        id="gafas_de_sol_de_jugador",
        name="Gafas de sol de montura negra de jugador",
        display_name="Gafas de Sol de Jugador",
        weight_kg=0.1,
        affordances=["examinar", "ponerse", "quitarse", "ocultar", "entregar"],
        properties={"reveals_hud": True, "is_sunglasses": True}
    ))
    sheet.inventory.add_item(PhysicalItem(
        id="vaso_cafe_frio",
        name="Vaso de café tibio con dos de azúcar",
        display_name="Café con dos de Azúcar",
        weight_kg=0.3,
        affordances=["beber", "ofrecer", "examinar"],
        properties={"restores_energy": 0.25}
    ))
    sheet.inventory.add_item(PhysicalItem(
        id="libreta_cajero",
        name="Libreta de registro de caja bancaria",
        display_name="Libreta de Caja",
        weight_kg=0.4,
        affordances=["examinar", "escribir"],
        properties={}
    ))

    # 2. Habilidades procedimentales
    sheet.add_skill(ProceduralSkill(
        name="cuadre_de_caja_rutinario",
        description="Contar y clasificar billetes a gran velocidad siguiendo el manual de Free City Bank.",
        steps=["Separar billetes por denominación", "Pasar por contador ultravioleta", "Sellar resguardo"],
        prerequisites=["Fajo de billetes", "Sello de ventanilla"],
        mastery_narrative="Lo hace en piloto automático sin equivocarse en un solo centavo tras 5 años en caja.",
        creative_variants=["Doblar las esquinas de los billetes viejos para facilitar el conteo rápido"]
    ))
    sheet.add_skill(ProceduralSkill(
        name="protocolo_de_victima_de_atraco",
        description="Respuesta sumisa ante asaltos a mano armada para minimizar riesgos.",
        steps=["Manos arriba despacio", "Tirarse al suelo boca abajo", "No mirar a los ojos del agresor"],
        prerequisites=["Estar vivo en el banco"],
        mastery_narrative="Ha vivido más de 400 atracos sin sufrir heridas gracias a su total sumisión.",
        creative_variants=["Avisar en voz baja al compañero para que no haga movimientos bruscos"]
    ))

    # 3. Conocimiento epistémico inicial
    sheet.knowledge.add_knowledge(
        topic="Reglamento Operativo Bancario",
        insight="Ante cualquier asalto armado, el dinero está asegurado; la prioridad es preservar la integridad y no resistirse jamás.",
        provenance_type="literature",
        source_details={"title": "Manual del Empleado de Free City Bank", "author": "Recursos Humanos"},
        confidence=1.0,
        tags=["banco", "reglamento", "seguridad"]
    )

    # 4. Relaciones sociales
    sheet.add_social_relationship(SocialDossier(
        target_name="Buddy",
        relationship="Mejor amigo y guardia de seguridad de la entrada",
        sentiment="Afecto fraternal profundo y lealtad absoluta",
        epistemic_trust=0.95,
        shared_history=["Desayunan juntos cada mañana en el puesto de café", "Se tiran juntos al suelo durante cada asalto"]
    ))
    sheet.add_social_relationship(SocialDossier(
        target_name="Marta",
        relationship="Antigua compañera de ventanilla (ahora en paro/reinvención)",
        sentiment="Aprecio y curiosidad por su valentía de marcharse del banco",
        epistemic_trust=0.85,
        shared_history=["Compartieron el turno de tarde durante tres años antes de su renuncia"]
    ))
    sheet.add_social_relationship(SocialDossier(
        target_name="Bruno",
        relationship="Maestro panadero del barrio este",
        sentiment="Respeto y simpatía; le compra bollos los sábados",
        epistemic_trust=0.75,
        shared_history=["Conversaciones breves mientras compra hogazas recién horneadas"]
    ))

    # 5. Teoría de la Mente (Modelos mentales de otros)
    tom_julian = sheet.tom.get_or_create_model("Julian", default_intent="Gerente Bancario")
    tom_julian.second_order_beliefs["imagen_que_tiene_de_mi"] = "Cajero dócil, pusilánime y predecible que jamás desafiaría el orden bancario"

    # 6. Plan jerárquico auto-currículo inicial
    sheet.planner.generate_plan_from_existential_dream(
        dream=sheet.psyche.existential_longing,
        role=sheet.current_role,
        unlocked_autonomy=False
    )
    return sheet

def create_bruno_archetype() -> CharacterSheet:
    identity = FixedIdentity(
        name="Bruno",
        age=56,
        gender="Masculino",
        cognitive_style="Metódico, tradicionalista, severo pero de gran corazón; venera el oficio manual",
        core_values=["Paciencia artesanal", "Honradez en el comercio", "Orgullo del trabajo bien hecho", "Dignidad"]
    )
    psyche = PsycheProfile(
        dreams_and_hopes=[
            "Transmitir su legado y recetas de masa madre a un aprendiz digno antes de jubilarse",
            "Que la gente de Free City vuelva a valorar el sabor del pan cocido con leña de roble",
            "Comprar un molino de piedra propio para no depender de distribuidores industriales"
        ],
        rational_fears=[
            "Que la inflación y los impuestos corporativos de Julian le obliguen a cerrar su tahona",
            "Que un incendio en el horno destruya el cultivo centenario de masa madre",
            "Perder la fuerza en las muñecas para amasar"
        ],
        irrational_phobias=[
            PhobiaTrigger(
                name="Olor a químicos y moho negro",
                keywords=["quimico", "moho", "podrido", "pesticida"],
                reaction_narrative="Tose espantado, se tapa la nariz con un trapo blanco y ventila histéricamente el obrador",
                intensity=0.75
            )
        ],
        passions=["Masa madre viva de 15 años", "Harina de centeno integral", "Horno de leña de piedra refractaria"],
        aversiones=["El pan de molde embolsado", "Las franquicias de comida rápida", "Los especuladores de corbata"],
        existential_longing="Demostrar que algo hecho con paciencia vale más que mil productos hechos a toda prisa"
    )
    pad = PADCoordinates(pleasure=0.30, arousal=0.35, dominance=0.40)
    sheet = CharacterSheet(identity, initial_role="Panadero Artesanal (Maestro)", psyche=psyche, initial_pad=pad)

    # 1. Inventario tangible
    sheet.inventory.free_bucks = 45.0
    sheet.inventory.add_item(PhysicalItem(
        id="pala_de_horno",
        name="Pala de madera de roble macizo para horno",
        display_name="Pala de Horno Artesanal",
        weight_kg=2.5,
        affordances=["blandir", "hornear", "examinar"],
        properties={"weapon_type": "defensa_pesada", "damage": 15}
    ))
    sheet.inventory.add_item(PhysicalItem(
        id="hogaza_pan_rustico",
        name="Hogaza de pan rústico de masa madre recién horneada",
        display_name="Hogaza de Pan Rústico",
        weight_kg=1.0,
        affordances=["comer", "vender", "ofrecer", "examinar"],
        properties={"nutrition": 0.8, "price": 5.0}
    ))
    sheet.inventory.add_item(PhysicalItem(
        id="cultivo_madre_15anos",
        name="Tarro de cultivo centenario de masa madre de 15 años",
        display_name="Masa Madre de 15 años",
        weight_kg=0.8,
        affordances=["examinar", "alimentar"],
        properties={"sacred_craft": True}
    ))

    # 2. Habilidades
    sheet.add_skill(ProceduralSkill(
        name="elaborar_pan_de_masa_madre",
        description="Creación de hogazas rústicas de larga fermentación sin aditivos químicos.",
        steps=[
            "Refrescar el cultivo de masa madre madre con harina de fuerza y agua reposada",
            "Autólisis de la harina y agua durante 45 minutos a 22 °C",
            "Amasado francés con pliegues cada 30 minutos durante 3 horas",
            "Fermentación en frío retardada a 4 °C durante 18 horas",
            "Greñado y horneado en piedra a 240 °C con inyección de vapor de agua"
        ],
        prerequisites=["Masa madre activa", "Horno de piedra refractaria", "Pala de madera"],
        mastery_narrative="Perfeccionado tras 35 años de madrugones y miles de horneadas.",
        creative_variants=["Incorporar nueces y pasas si la cosecha de trigo viene baja en proteína"]
    ))

    # 3. Libros y conocimiento
    sheet.knowledge.record_book_read(
        title="Tratado de Tahonas y Fermentaciones de Free City",
        author="Maestro Elio",
        topic="Masa madre y microbiología panadera",
        key_insights=[
            "La fermentación salvaje requiere 24 horas a 21 °C para acidificar el gluten sin amargar la miga.",
            "El vapor en los primeros 10 minutos de cocción gelatiniza los almidones exteriores creando la corteza crujiente."
        ]
    )

    # 4. Relaciones
    sheet.add_social_relationship(SocialDossier(
        target_name="Marta",
        relationship="Aprendiz prometedora y colaboradora en el obrador",
        sentiment="Afecto paternal exigente; ve en ella el relevo generacional que tanto buscaba",
        epistemic_trust=0.90,
        shared_history=["Le enseñó a alimentar la masa madre", "La acogió tras enterarse de su renuncia al banco"]
    ))
    sheet.add_social_relationship(SocialDossier(
        target_name="Guy",
        relationship="Cliente habitual de los sábados",
        sentiment="Simpatía condescendiente; buen muchacho pero le apena verlo sumiso en el banco",
        epistemic_trust=0.70,
        shared_history=["Le regala a veces una rosquilla recién horneada los fines de semana"]
    ))
    sheet.add_social_relationship(SocialDossier(
        target_name="Julian",
        relationship="Especulador inmobiliario y prestamista bancario",
        sentiment="Desprecio ético y cautela extrema; intentó comprar su local a precio de saldo",
        epistemic_trust=0.20,
        shared_history=["Discusión acalorada cuando Julian le ofreció convertir la panadería en un cajero automático"]
    ))

    # 5. Instituciones y deudas morales
    sheet.institutions.moral_ledger.record_favor("Marta", 0.70, "Le ayuda con las tareas pesadas de molienda y limpieza del obrador.")
    sheet.institutions.moral_ledger.record_grievance("Julian", 0.90, "Envió inspectores fiscales con multas infundadas para asfixiar el negocio.")

    # 6. Plan jerárquico
    sheet.planner.generate_plan_from_existential_dream(
        dream=sheet.psyche.dreams_and_hopes[0],
        role=sheet.current_role,
        unlocked_autonomy=False
    )
    return sheet

def create_marta_archetype() -> CharacterSheet:
    identity = FixedIdentity(
        name="Marta",
        age=29,
        gender="Femenino",
        cognitive_style="Analítica, escéptica, audaz; no acepta dogmas sin verificar la causa raíz",
        core_values=["Independencia personal", "Verdad y transparencia", "Justicia social", "Solidaridad"]
    )
    psyche = PsycheProfile(
        dreams_and_hopes=[
            "Fundar una cooperativa comunitaria que una panadería honesta con una biblioteca popular",
            "Publicar una crónica que revele las manipulaciones financieras y la artificialidad de Free City",
            "Ver a sus antiguos compañeros del banco despertar y negarse a ser rehenes pasivos"
        ],
        rational_fears=[
            "Quedarse sin ahorros antes de aprender a sostenerse de su nuevo oficio",
            "Ser perseguida o silenciada por los abogados de la corporación bancaria",
            "Que la comunidad prefiera la comodidad del engaño a la dureza de la verdad"
        ],
        irrational_phobias=[
            PhobiaTrigger(
                name="Lugares cerrados sin ventanas y rejas metálicas",
                keywords=["rejas", "boveda", "encerrado", "jaula", "calabozo"],
                reaction_narrative="Hiperventila, siente opresión en el pecho y busca compulsivamente la puerta de salida",
                intensity=0.80
            )
        ],
        passions=["Investigación documental", "Amasar con Bruno", "Libros de sociología y economía crítica"],
        aversiones=["La hipocresía corporativa", "Los contratos con letra pequeña", "El conformismo pasivo"],
        existential_longing="Vivir una vida de la que sea autora consciente, sin arrepentirse de haber dicho la verdad"
    )
    pad = PADCoordinates(pleasure=0.20, arousal=0.45, dominance=0.35)
    sheet = CharacterSheet(identity, initial_role="En paro (Aspirante a Panadera y Cronista)", psyche=psyche, initial_pad=pad)
    sheet.change_role("En paro (Aspirante a Panadera y Cronista)", "Renuncia voluntaria a Free City Bank tras constatar irregularidades contables y la artificialidad del sistema")

    # 1. Inventario
    sheet.inventory.free_bucks = 10.0
    sheet.inventory.add_item(PhysicalItem(
        id="cuaderno_auditoria",
        name="Cuaderno manuscrito con extractos y pruebas contables",
        display_name="Cuaderno de Auditoría Bancaria",
        weight_kg=0.5,
        affordances=["examinar", "leer", "ocultar", "entregar"],
        properties={"evidence": True, "secret": True}
    ))
    sheet.inventory.add_item(PhysicalItem(
        id="tarro_masa_aprendiz",
        name="Tarro pequeño de masa madre de centeno en cultivo",
        display_name="Tarro de Aprendiz de Panadería",
        weight_kg=0.6,
        affordances=["examinar", "alimentar"],
        properties={}
    ))

    # 2. Habilidades
    sheet.add_skill(ProceduralSkill(
        name="auditoria_forense_de_libros_contables",
        description="Descubrir discrepancias, transferencias fantasma y desvíos en registros contables.",
        steps=["Cruzar extractos diarios con libro mayor", "Rastrear cuentas offshore y partidas sin concepto", "Documentar firmas duplicadas"],
        prerequisites=["Libro contable o balance financiero", "Calculadora"],
        mastery_narrative="Descubrió el desvío de fondos de la gerencia antes de dimitir.",
        creative_variants=["Ocultar copias de respaldo en libretas manuscritas para no dejar rastro digital"]
    ))
    sheet.add_skill(ProceduralSkill(
        name="alimentar_y_cuidar_masa_madre",
        description="Mantenimiento de colonias microbianas para fermentación panadera.",
        steps=["Pesar masa y añadir igual parte de agua y harina de centeno", "Mezclar hasta homogeneizar", "Dejar fermentar a temperatura estable"],
        prerequisites=["Tarro de masa madre", "Báscula de cocina"],
        mastery_narrative="Aprendido de Bruno; logró mantener vivo el fermento durante tres semanas consecutivas.",
        creative_variants=["Usar agua de manantial filtrada si el agua del grifo tiene exceso de cloro"]
    ))

    # 3. Libros
    sheet.knowledge.record_book_read(
        title="Crónica Económica Oculta de Free City",
        author="Anónimo",
        topic="Sistemas monetarios y poder corporativo",
        key_insights=[
            "El banco central mantiene a los ciudadanos en un ciclo de endeudamiento permanente para evitar la disidencia.",
            "La autosuficiencia alimentaria y artesanal es el primer paso para desobedecer mandatos corporativos."
        ]
    )

    # 4. Relaciones
    sheet.add_social_relationship(SocialDossier(
        target_name="Bruno",
        relationship="Maestro de tahona y figura tutelar",
        sentiment="Gratitud profunda, lealtad y respeto por su sabiduría honesta",
        epistemic_trust=0.92,
        shared_history=["Le dio cobijo y trabajo de aprendiz el mismo día que dejó el banco"]
    ))
    sheet.add_social_relationship(SocialDossier(
        target_name="Guy",
        relationship="Antiguo compañero de ventanilla",
        sentiment="Afecto sincero y deseo de que despierte de su letargo sumiso",
        epistemic_trust=0.82,
        shared_history=["Compartieron café y quejas diarias durante años"]
    ))
    sheet.add_social_relationship(SocialDossier(
        target_name="Julian",
        relationship="Antiguo jefe y gerente de inversiones",
        sentiment="Indignación ética y desconfianza total; conoce sus tácticas predatorias",
        epistemic_trust=0.15,
        shared_history=["Presenció cómo Julian falsificaba informes de solvencia de clientes humildes"]
    ))

    # 5. Moral ledger
    sheet.institutions.moral_ledger.record_favor("Bruno", 0.90, "La rescató del desamparo laboral enseñándole un oficio ancestral.")

    # 6. Plan jerárquico
    sheet.planner.generate_plan_from_existential_dream(
        dream=sheet.psyche.dreams_and_hopes[1],
        role=sheet.current_role,
        unlocked_autonomy=False
    )
    return sheet

def create_julian_archetype() -> CharacterSheet:
    identity = FixedIdentity(
        name="Julian",
        age=45,
        gender="Masculino",
        cognitive_style="Dogmático, analítico, utilitarista; solo cree en incentivos económicos y jerarquías de poder",
        core_values=["Eficacia", "Maximización de rentabilidad", "Control institucional", "Prestigio social"]
    )
    psyche = PsycheProfile(
        dreams_and_hopes=[
            "Ser nombrado miembro del Consejo Rector de Free City Financial Corporation",
            "Monopolizar el crédito comercial de todos los pequeños negocios del distrito centro",
            "Retirarse en un ático de lujo blindado con vistas a toda la metrópolis"
        ],
        rational_fears=[
            "Una auditoría federal imprevista que destape sus operaciones con fondos fantasmas",
            "Un pánico bancario masivo donde los ciudadanos retiren todos sus depósitos a la vez",
            "Perder su posición de estatus y prestigio social frente a sus pares"
        ],
        irrational_phobias=[
            PhobiaTrigger(
                name="Manchas de grasa o suciedad en su traje de sastrería",
                keywords=["mancha", "grasa", "sucio", "polvo", "harina"],
                reaction_narrative="Se aparta con asco visceral, sacude su chaqueta compulsivamente y exige desinfectante a gritos",
                intensity=0.70
            )
        ],
        passions=["Trajes de lana italiana a medida", "Vinos caros de reserva", "Gráficos de rendimiento bursátil trimestral"],
        aversiones=["Los sindicatos obreros", "La caridad sin retorno", "La gente que huele a sudor o harina"],
        existential_longing="Tener tanto poder financiero que ninguna ley ni persona pueda jamás contradecirle"
    )
    pad = PADCoordinates(pleasure=0.10, arousal=0.30, dominance=0.85)
    sheet = CharacterSheet(identity, initial_role="Banquero Inversionista (Gerente)", psyche=psyche, initial_pad=pad)

    # 1. Inventario
    sheet.inventory.free_bucks = 550.0
    sheet.inventory.add_item(PhysicalItem(
        id="reloj_oro_suizo",
        name="Reloj de oro de alta relojería suiza",
        display_name="Reloj de Oro Suizo",
        weight_kg=0.2,
        affordances=["examinar", "ponerse", "ostentar"],
        properties={"luxury": True}
    ))
    sheet.inventory.add_item(PhysicalItem(
        id="expediente_embargo_tahona",
        name="Expediente de ejecución hipotecaria de la panadería este",
        display_name="Expediente de Ejecución de Tahona",
        weight_kg=0.4,
        affordances=["examinar", "firmar", "ejecutar"],
        properties={"legal_threat": True}
    ))

    # 2. Habilidades
    sheet.add_skill(ProceduralSkill(
        name="arbitraje_financiero_de_activos",
        description="Especulación con instrumentos de deuda para absorber locales comerciales en mora.",
        steps=["Identificar negocios con problemas de liquidez", "Reclasificar deuda como de alto riesgo", "Ejecutar hipoteca garantizada"],
        prerequisites=["Terminal de operaciones bursátiles", "Sello notarial"],
        mastery_narrative="Ha cerrado más de 80 ejecuciones de pequeños comercios en su carrera.",
        creative_variants=["Ofrecer refinanciaciones con intereses ocultos para acelerar la quiebra"]
    ))

    # 3. Libros
    sheet.knowledge.record_book_read(
        title="Tratado de Dominación Financiera y Mercado Libre",
        author="Vance Sterling",
        topic="Mecánica de poder bancario y mercados de capitales",
        key_insights=[
            "Quien controla el flujo de crédito determina qué comercios viven y cuáles mueren en la ciudad.",
            "La culpa moral es una ineficiencia que debe eliminarse del análisis de riesgo."
        ]
    )

    # 4. Relaciones
    sheet.add_social_relationship(SocialDossier(
        target_name="Guy",
        relationship="Subordinado de ventanilla dócil y prescindible",
        sentiment="Condescendencia absoluta; lo considera un engranaje reemplazable sin ambición",
        epistemic_trust=0.50,
        shared_history=["Le exige cuadres perfectos al final del turno sin mirarle a la cara"]
    ))
    sheet.add_social_relationship(SocialDossier(
        target_name="Bruno",
        relationship="Panadero terco endeudado",
        sentiment="Irritación; no entiende por qué rechaza ofertas millonarias por su viejo local",
        epistemic_trust=0.30,
        shared_history=["Múltiples reuniones fallidas intentando forzar el desalojo de su panadería"]
    ))
    sheet.add_social_relationship(SocialDossier(
        target_name="Marta",
        relationship="Ex-empleada rebelde y resentida",
        sentiment="Rencor y vigilancia discreta; teme que hable de más sobre los libros contables",
        epistemic_trust=0.40,
        shared_history=["Le negó el certificado de buena conducta cuando presentó su dimisión"]
    ))

    # 5. Plan
    sheet.planner.generate_plan_from_existential_dream(
        dream=sheet.psyche.dreams_and_hopes[1],
        role=sheet.current_role,
        unlocked_autonomy=False
    )
    return sheet

def load_default_population() -> dict:
    """Carga y devuelve el diccionario con los cuatro personajes base enriquecidos."""
    return {
        "Guy": create_guy_archetype(),
        "Bruno": create_bruno_archetype(),
        "Marta": create_marta_archetype(),
        "Julian": create_julian_archetype()
    }
