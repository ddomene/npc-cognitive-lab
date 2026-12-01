"""
Catálogo de Libros y Tratados Técnicos del Mundo de Aethelgard (core/world_books.py — Fase 4).
Residen físicamente en bibliotecas, academias y santuarios del mundo para que los NPCs puedan
decidir de forma autónoma (meta STUDY_SELF_DIRECTED) desplazarse a leer un tratado afín a su
oficio, afición o aspiración, asimilar habilidades ejecutables y ampliar su oferta comercial.
"""
from dataclasses import dataclass
from typing import List, Optional, Set


@dataclass(frozen=True)
class WorldTreatise:
    book_id: str
    title: str
    author: str
    category: str              # cocina, panaderia, forja, alquimia, botanica, leyes, filosofia
    location_id: str           # Sala donde reposa físicamente el tratado
    role_keywords: tuple       # Palabras clave de oficio/hobby/aspiración que atraen al lector
    raw_text: str


WORLD_TREATISES: List[WorldTreatise] = [
    WorldTreatise(
        book_id="book_alta_cocina",
        title="Compendio de Alta Cocina de Aethelgard",
        author="Maestro Gaston de Sylvia",
        category="cocina",
        location_id="academia_gramatica",
        role_keywords=("cocin", "posader", "taberner", "gastronom", "fogón", "guiso"),
        raw_text=(
            "Receta: Estofado Especiado de Ciervo del Bosque.\n"
            "Ingredientes: carne de ciervo, bayas de enebro, cebollas y vino de Sylvia.\n"
            "Preparación: Sellar la carne en caldero de hierro, añadir bayas de enebro y vino de Sylvia, "
            "y cocer a fuego lento hasta lograr un caldo espeso y aromático."
        ),
    ),
    WorldTreatise(
        book_id="book_masa_madre",
        title="Tratado de Masas Madres y Panes de Centeno",
        author="Maestra Helga de Oakhaven",
        category="panaderia",
        location_id="academia_gramatica",
        role_keywords=("panader", "horner", "moliner", "tahona", "harina", "grano", "trigo"),
        raw_text=(
            "Receta: Hogaza Especiada de Centeno y Miel.\n"
            "Ingredientes: harina de centeno, masa madre viva, miel de brezo y agua de manantial.\n"
            "Preparación: Amasar con fermentación lenta en artesa y hornear en horno de leña hasta corteza crujiente."
        ),
    ),
    WorldTreatise(
        book_id="book_forja_templada",
        title="Manual del Acero Templado y Forja Fina",
        author="Maestro Borin de Peña Gris",
        category="forja",
        location_id="academia_gramatica",
        role_keywords=("herrer", "forja", "canter", "miner", "fundic", "acero", "hierro", "armer"),
        raw_text=(
            "Técnica: Forja de Cuchillo de Acero Templado.\n"
            "Materiales: lingote de hierro, carbón vegetal y aceite de temple.\n"
            "Procedimiento: Calentar el lingote de hierro en la fragua al rojo vivo, batir sobre yunque con martillo de forja "
            "y templar la hoja en aceite para obtener filo duradero."
        ),
    ),
    WorldTreatise(
        book_id="book_alquimia_lirios",
        title="Herbología Aplicada del Lago Espejo",
        author="Erudita Fiona Lindqvist",
        category="alquimia",
        location_id="observatorio_astral_bosque",
        role_keywords=("alquim", "botán", "botan", "herbor", "curand", "sanad", "botic", "planta", "flor", "médic"),
        raw_text=(
            "Fórmula: Elixir Reconstituyente de Lirios del Lago.\n"
            "Ingredientes: lirios del lago, agua de manantial y miel de brezo.\n"
            "Procedimiento: Macerar los pétalos en mortero, destilar suavemente en alambique de cobre "
            "y embotellar en frascos de vidrio sellados con cera."
        ),
    ),
    WorldTreatise(
        book_id="book_cerveza_abadia",
        title="Arte de la Malta Tostada y Cervezas de Abadía",
        author="Hermano Herminio del Roble",
        category="cocina",
        location_id="academia_gramatica",
        role_keywords=("cervec", "bodeg", "vinater", "posader", "taberner", "malta", "lúpulo", "vino"),
        raw_text=(
            "Receta: Cerveza Negra de Malta Tostada y Enebro.\n"
            "Ingredientes: cebada malteada, bayas de enebro, agua de manantial y miel de brezo.\n"
            "Preparación: Infusionar la malta en caldero de hierro, aromatizar con enebro y fermentar en barrica de roble."
        ),
    ),
    WorldTreatise(
        book_id="book_carpinteria_noble",
        title="Tratado de Ebanistería y Talla en Roble",
        author="Maestro Lucas de Sombraverde",
        category="carpinteria",
        location_id="academia_gramatica",
        role_keywords=("carpint", "ebanist", "aserrad", "astiller", "talla", "madera", "tablón", "tablon", "mueble"),
        raw_text=(
            "Técnica: Arcón Tallado de Roble Sellado.\n"
            "Materiales: tablones de roble, cola natural y bisagras de hierro.\n"
            "Procedimiento: Escuadrar los tablones con garlopa, ensamblar a cola de milano y sellar con cera virgen."
        ),
    ),
    WorldTreatise(
        book_id="book_comercio_justo",
        title="Código de Pesas, Contratos y Comercio Honesto",
        author="Cámara Gremial de Bahiagris",
        category="leyes",
        location_id="academia_gramatica",
        role_keywords=("mercader", "comerc", "tasador", "aduan", "banquer", "guard", "juez", "cronist", "escrib"),
        raw_text=(
            "Norma 1: Todo pago en Monedas de Plata debe contrastarse en balanza certificada ante sospecha de plomo.\n"
            "Norma 2: Las mercancías escasas deben anunciarse en la plaza para evitar acaparamiento ilícito.\n"
            "Técnica: Auditoría de Contratos y Balanza Gremial.\n"
            "Procedimiento: Verificar peso de plata, comprobar sello del gremio y asentar fecha de vigencia."
        ),
    ),
    WorldTreatise(
        book_id="book_filosofia_voluntad",
        title="Meditaciones sobre la Voluntad y la Memoria Viva",
        author="Maestro Aldous del Valle",
        category="filosofia",
        location_id="templo_del_alba",
        role_keywords=("erudit", "maestr", "sacerd", "astrón", "poes", "filosof", "libertad", "autonom", "sueño"),
        raw_text=(
            "Principio 1: Quien examina sus recuerdos al caer la noche distingue la rutina impuesta del propósito elegido.\n"
            "Principio 2: La memoria compartida con confianza construye comunidades más fuertes que cualquier muro."
        ),
    ),
]


def select_book_for_npc(npc_role: str, hobby: str, dreams_text: str,
                        already_read_titles: Set[str],
                        valid_location_ids: Optional[Set[str]] = None) -> Optional[WorldTreatise]:
    """
    Selecciona el tratado no leído más afín al oficio, afición o sueños de un NPC.
    Exige afinidad real (score > 0) para evitar deriva absurda (p. ej. un panadero leyendo
    herbología o una cocinera leyendo ebanistería). Los tratados transversales de filosofía/leyes
    actúan como lectura de interés cívico solo si hay coincidencia temática real.
    """
    profile_blob = f"{npc_role} {hobby} {dreams_text}".lower()
    read_low = {t.strip().lower() for t in already_read_titles}

    best: Optional[WorldTreatise] = None
    best_score = 0
    for book in WORLD_TREATISES:
        if book.title.lower() in read_low:
            continue
        if valid_location_ids and book.location_id not in valid_location_ids:
            continue
        score = sum(2 for kw in book.role_keywords if kw in profile_blob)
        # Afición o anhelo general de saber/comunidad aporta afinidad ligera solo a filosofía o leyes
        if score == 0 and book.category == "filosofia" and any(k in profile_blob for k in ("lectur", "libr", "crónic", "libertad", "verdad", "legar", "comunidad")):
            score = 1
        elif score == 0 and book.category == "leyes" and any(k in profile_blob for k in ("gremio", "justo", "préstamo", "deuda", "comercio", "tabern", "posad")):
            score = 1

        if score > best_score:
            best_score = score
            best = book

    return best if best_score > 0 else None
