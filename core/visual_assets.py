"""
Generador Procedimental de Retratos de NPCs (Avatares SVG) y Viñetas de Ubicaciones para Aethelgard.
Produce gráficos vectoriales SVG nítidos, hermosos y ligeros, adaptados a:
- NPCs: sexo (masculino/femenino), edad (joven, adulto, maduro, anciano), oficio (gorros, vestimentas, accesorios) y paleta de clan.
- Ubicaciones: bioma, tipo de espacio (público, comercial, privado) y silueta arquitectónica/paisajística emblemática.
"""

import hashlib
from typing import Dict, Any, Optional

def _hash_seed(text: str) -> int:
    return int(hashlib.md5(text.encode('utf-8')).hexdigest()[:8], 16)


def _safe_svg_token(prefix: str, seed: int) -> str:
    """Genera identificadores SVG estrictamente alfanuméricos para impedir inyección XML/XSS."""
    return f"{prefix}_{int(seed) & 0xFFFFFFFF:08x}"


def generate_npc_avatar_svg(npc: Dict[str, Any], size: int = 64) -> str:
    """Genera un avatar SVG de alta fidelidad para cualquier NPC según sexo, edad, oficio y clan."""
    name = str(npc.get("name", "Habitante"))
    size = max(16, min(512, int(size)))
    gender = str(npc.get("gender", "Masculino")).capitalize()
    age = int(npc.get("age", 35))
    role = str(npc.get("role", "Habitante")).lower()
    family = str(npc.get("family", "Gremio Libre"))
    
    seed = _hash_seed(name)
    grad_id = _safe_svg_token("grad", seed)
    clip_id = _safe_svg_token("clip", seed)
    
    # 1. Paleta de piel según bioma/edad/oficio
    skin_tones = ["#f8d5b8", "#f3c7a3", "#e0b08a", "#d49a70", "#c68656"]
    if any(k in role for k in ["vidriero", "especias", "caravana", "árabe", "oasis", "dunas"]):
        skin_color = "#c68656" if seed % 2 == 0 else "#d49a70"
    elif any(k in role for k in ["glaciar", "hielo", "nieve", "montañés", "cumbres", "taiga"]):
        skin_color = "#fce2cf" if gender == "Femenino" else "#f3c7a3"
    elif any(k in role for k in ["minero", "cantero", "fundidor", "carbonero", "herrador"]):
        skin_color = "#d9a780"
    else:
        skin_color = skin_tones[seed % len(skin_tones)]
        
    skin_shadow = "#b87c56" if skin_color in ["#c68656", "#d49a70"] else "#cda180"

    # 2. Color y estilo de cabello según edad y sexo
    if age >= 55:
        hair_colors = ["#cbd5e1", "#e2e8f0", "#94a3b8", "#f1f5f9"]
    elif age >= 45:
        hair_colors = ["#475569", "#57534e", "#3f3f46", "#78716c"]
    else:
        hair_palette = ["#78350f", "#451a03", "#172554", "#18181b", "#854d0e", "#b45309", "#292524"]
        hair_colors = [hair_palette[seed % len(hair_palette)]]
    hair_color = hair_colors[seed % len(hair_colors)]

    # 3. Ropajes y colores según clan y oficio
    family_colors = {
        "Familia Miller": ("#fef3c7", "#d97706", "Panadería"),
        "Familia Thorne": ("#ecfccb", "#65a30d", "Agricultura"),
        "Familia Lindqvist": ("#e0f2fe", "#0284c7", "Pesca"),
        "Familia Stonehammer": ("#f1f5f9", "#475569", "Cantería"),
        "Familia Beaumont": ("#f3e8ff", "#9333ea", "Comercio"),
        "Familia Sterling": ("#ffedd5", "#ea580c", "Forja"),
        "Familia Hawthorne": ("#dcfce7", "#16a34a", "Herbolaria"),
        "Familia Vane": ("#e0e7ff", "#4338ca", "Navegación"),
        "Familia Ravenwood": ("#dcfce7", "#15803d", "Guardabosques"),
        "Familia Al-Khatib": ("#fef3c7", "#b45309", "Artesanía Dunas"),
        "Familia Frostborn": ("#e0f2fe", "#0284c7", "Montaña"),
        "Familia Calderón": ("#fee2e2", "#dc2626", "Volcán"),
        "Familia Morla": ("#ecfccb", "#4d7c0f", "Ciénaga"),
        "Comunidad El Roble": ("#fef3c7", "#d97706", "Posada"),
        "Templo del Alba": ("#fffbeb", "#f59e0b", "Sacerdocio"),
        "Academia del Valle": ("#ede9fe", "#7c3aed", "Erudición"),
        "Comunidad de las Damas": ("#fce7f3", "#be123c", "Salón de Damas")
    }
    tunic_light, tunic_dark, _ = family_colors.get(family, ("#e2e8f0", "#334155", "Comunal"))

    # Fondos degradados elegantes
    bg_start = tunic_dark
    bg_end = "#0b1320"

    # Detalles de oficio
    is_cook_baker = any(k in role for k in ["panadero", "cocinera", "hornero", "amasador"])
    is_smith = any(k in role for k in ["herrero", "forjador", "fundidor", "calderero"])
    is_miner = any(k in role for k in ["minero", "cantero", "picapedrero", "barrenista", "geoda"])
    is_sailor = any(k in role for k in ["pescador", "patrona", "capitán", "navegante", "barcaza", "redera", "buzo"])
    is_scholar = any(k in role for k in ["profesor", "escribano", "notario", "rector", "cronista", "astróloga", "archivera"])
    is_doctor = any(k in role for k in ["boticaria", "herbolaria", "curandera", "alquimista"])
    is_priest = any(k in role for k in ["sacerdotisa", "prior", "novicia", "templo"])
    is_bard = any(k in role for k in ["barda", "cantora", "juglar"])
    is_guard = any(k in role for k in ["guardia", "sargento", "vigía", "centinela", "patrulla", "cazador"])
    is_night_watch = any(k in role for k in ["rondador", "sereno", "farol", "patrulla nocturna"])
    is_courtesan = any(k in role for k in ["madame", "damas", "tertulia y galantería", "cantora y dama", "naipes y brindis", "danza y confidencias", "meretriz", "cortesana"]) or family == "Comunidad de las Damas"


    # Elementos SVG
    elements = []
    
    # Base circular de fondo con degradado
    elements.append(f'''
      <defs>
        <radialGradient id="{grad_id}" cx="50%" cy="40%" r="60%">
          <stop offset="0%" stop-color="{bg_start}" stop-opacity="0.8"/>
          <stop offset="100%" stop-color="{bg_end}" stop-opacity="1"/>
        </radialGradient>
        <clipPath id="{clip_id}">
          <circle cx="50" cy="50" r="46"/>
        </clipPath>
      </defs>
      <circle cx="50" cy="50" r="48" fill="url(#{grad_id})" stroke="{tunic_dark}" stroke-width="2.5"/>
      <g clip-path="url(#{clip_id})">
    ''')

    # Cuerpo / Hombros y Ropa
    if is_cook_baker:
        elements.append(f'''
          <!-- Túnica de Tahona / Cocina -->
          <path d="M 20 100 Q 24 70 50 70 Q 76 70 80 100 Z" fill="#f8fafc" stroke="#cbd5e1" stroke-width="1.5"/>
          <path d="M 44 70 L 50 82 L 56 70 Z" fill="#dc2626"/>
          <circle cx="50" cy="88" r="2.5" fill="#94a3b8"/>
        ''')
    elif is_smith or is_miner:
        elements.append(f'''
          <!-- Peto de Cuero Curtido y Mandil de Herrero -->
          <path d="M 18 100 Q 24 68 50 68 Q 76 68 82 100 Z" fill="#78350f" stroke="#451a03" stroke-width="1.5"/>
          <path d="M 32 68 L 36 100 M 68 68 L 64 100" stroke="#b45309" stroke-width="3"/>
          <rect x="42" y="74" width="16" height="20" rx="2" fill="#57534e" stroke="#292524" stroke-width="1"/>
        ''')
    elif is_courtesan:
        elements.append(f'''
          <!-- Vestido Elegante de Seda y Terciopelo Carmesí con Brocado -->
          <path d="M 18 100 Q 24 66 50 66 Q 76 66 82 100 Z" fill="#9f1239" stroke="#4c0519" stroke-width="1.5"/>
          <path d="M 34 66 Q 50 80 66 66 L 70 100 L 30 100 Z" fill="#881337"/>
          <!-- Encaje Dorado y Joya de Escote -->
          <path d="M 38 68 Q 50 76 62 68" stroke="#f59e0b" stroke-width="2" fill="none"/>
          <circle cx="50" cy="74" r="3" fill="#fbbf24" stroke="#d97706" stroke-width="1"/>
        ''')
    elif is_night_watch:
        elements.append(f'''
          <!-- Capa Oscura Encerada de Sereno con Esclavina y Farol -->
          <path d="M 16 100 Q 22 64 50 64 Q 78 64 84 100 Z" fill="#1e293b" stroke="#0f172a" stroke-width="2"/>
          <path d="M 22 66 Q 50 78 78 66 L 80 82 Q 50 90 20 82 Z" fill="#0f172a" opacity="0.8"/>
          <!-- Farol de Latón en Mano -->
          <rect x="74" y="68" width="10" height="15" rx="2" fill="#d97706" stroke="#78350f" stroke-width="1.2"/>
          <circle cx="79" cy="75" r="3.5" fill="#fef08a"/>
          <circle cx="79" cy="75" r="9" fill="#fbbf24" opacity="0.35"/>
          <line x1="79" y1="68" x2="79" y2="62" stroke="#d97706" stroke-width="1.5"/>
        ''')
    elif is_guard:
        elements.append(f'''
          <!-- Hombreras de Acero y Cota de Malla -->
          <path d="M 18 100 Q 24 66 50 66 Q 76 66 82 100 Z" fill="#475569" stroke="#1e293b" stroke-width="1.5"/>
          <path d="M 16 75 Q 32 65 42 74 Q 30 84 16 75 Z" fill="#94a3b8" stroke="#334155" stroke-width="1.2"/>
          <path d="M 84 75 Q 68 65 58 74 Q 70 84 84 75 Z" fill="#94a3b8" stroke="#334155" stroke-width="1.2"/>
          <circle cx="50" cy="78" r="4" fill="#f59e0b" stroke="#78350f" stroke-width="1"/>
        ''')
    elif is_priest:
        elements.append(f'''
          <!-- Hábito Devocional con Estola Dorada -->
          <path d="M 20 100 Q 25 68 50 68 Q 75 68 80 100 Z" fill="#ffffff" stroke="#e2e8f0" stroke-width="1.5"/>
          <path d="M 42 68 L 44 100 L 56 100 L 58 68 Z" fill="#f59e0b" stroke="#b45309" stroke-width="1"/>
          <circle cx="50" cy="78" r="3" fill="#ffffff"/>
        ''')
    elif is_scholar:
        elements.append(f'''
          <!-- Toga Académica de Terciopelo -->
          <path d="M 18 100 Q 24 66 50 66 Q 76 66 82 100 Z" fill="{tunic_dark}" stroke="#0f172a" stroke-width="1.5"/>
          <path d="M 36 68 Q 50 82 64 68 L 68 100 L 32 100 Z" fill="{tunic_light}" opacity="0.9"/>
          <path d="M 48 74 L 52 74 L 50 88 Z" fill="#f59e0b"/>
        ''')
    else:
        elements.append(f'''
          <!-- Túnica Artesanal y Cuello Camisero -->
          <path d="M 18 100 Q 24 68 50 68 Q 76 68 82 100 Z" fill="{tunic_dark}" stroke="#1e293b" stroke-width="1.5"/>
          <path d="M 40 68 L 50 78 L 60 68 Z" fill="{tunic_light}"/>
        ''')

    # Cuello
    elements.append(f'''
      <rect x="42" y="55" width="16" height="18" rx="2" fill="{skin_shadow}"/>
    ''')

    # Cabeza / Rostro
    if gender == "Femenino":
        elements.append(f'''
          <!-- Rostro Femenino -->
          <path d="M 32 40 C 32 25 68 25 68 40 C 68 56 58 65 50 65 C 42 65 32 56 32 40 Z" fill="{skin_color}" stroke="{skin_shadow}" stroke-width="1"/>
          <!-- Rubor Mejillas -->
          <circle cx="37" cy="48" r="4.5" fill="#f43f5e" opacity="0.25"/>
          <circle cx="63" cy="48" r="4.5" fill="#f43f5e" opacity="0.25"/>
        ''')
    else:
        elements.append(f'''
          <!-- Rostro Masculino -->
          <path d="M 30 38 C 30 24 70 24 70 38 C 70 55 64 66 50 66 C 36 66 30 55 30 38 Z" fill="{skin_color}" stroke="{skin_shadow}" stroke-width="1"/>
        ''')

    # Ojos y Cejas
    if gender == "Femenino":
        elements.append(f'''
          <!-- Ojos Expresivos Femeninos con Pestañas -->
          <path d="M 37 38 Q 42 35 46 38" stroke="#1e293b" stroke-width="1.8" fill="none"/>
          <circle cx="41.5" cy="40" r="2.5" fill="#0f172a"/>
          <circle cx="42.5" cy="39" r="0.8" fill="#ffffff"/>
          <path d="M 36 37 L 34 35 M 46 37 L 48 35" stroke="#1e293b" stroke-width="1"/>

          <path d="M 54 38 Q 58 35 63 38" stroke="#1e293b" stroke-width="1.8" fill="none"/>
          <circle cx="58.5" cy="40" r="2.5" fill="#0f172a"/>
          <circle cx="59.5" cy="39" r="0.8" fill="#ffffff"/>
          <path d="M 64 37 L 66 35 M 54 37 L 52 35" stroke="#1e293b" stroke-width="1"/>

          <path d="M 36 34 Q 42 31 47 33" stroke="{hair_color}" stroke-width="1.4" fill="none"/>
          <path d="M 53 33 Q 58 31 64 34" stroke="{hair_color}" stroke-width="1.4" fill="none"/>
        ''')
    else:
        elements.append(f'''
          <!-- Ojos Masculinos -->
          <ellipse cx="41" cy="39" rx="2.5" ry="2.2" fill="#0f172a"/>
          <circle cx="42" cy="38" r="0.8" fill="#ffffff"/>
          <ellipse cx="59" cy="39" rx="2.5" ry="2.2" fill="#0f172a"/>
          <circle cx="60" cy="38" r="0.8" fill="#ffffff"/>

          <path d="M 35 34 Q 41 31 47 34" stroke="{hair_color}" stroke-width="2.2" fill="none"/>
          <path d="M 53 34 Q 59 31 65 34" stroke="{hair_color}" stroke-width="2.2" fill="none"/>
        ''')

    # Nariz y Boca
    elements.append(f'''
      <!-- Nariz -->
      <path d="M 49 41 L 47 48 L 53 48" stroke="{skin_shadow}" stroke-width="1.3" fill="none"/>
    ''')
    if gender == "Femenino":
        elements.append(f'''
          <!-- Labios Cálidos -->
          <path d="M 44 54 Q 50 56 56 54" stroke="#e11d48" stroke-width="1.8" fill="none"/>
          <path d="M 46 54 Q 50 58 54 54" stroke="#be123c" stroke-width="1.2" fill="none"/>
        ''')
    else:
        elements.append(f'''
          <path d="M 44 55 Q 50 57 56 55" stroke="#99583d" stroke-width="1.5" fill="none"/>
        ''')

    # Líneas de Edad
    if age >= 50:
        elements.append(f'''
          <!-- Arrugas de Carácter / Experiencia -->
          <path d="M 43 28 Q 50 27 57 28" stroke="{skin_shadow}" stroke-width="1" opacity="0.6" fill="none"/>
          <path d="M 44 31 Q 50 30 56 31" stroke="{skin_shadow}" stroke-width="0.8" opacity="0.6" fill="none"/>
          <path d="M 34 44 Q 32 48 33 52 M 66 44 Q 68 48 67 52" stroke="{skin_shadow}" stroke-width="0.9" opacity="0.5" fill="none"/>
        ''')

    # Barba / Bigote (Hombres adultos o mayores)
    if gender == "Masculino" and (age >= 38 or is_smith or is_miner or is_sailor):
        if is_smith or "frostborn" in family.lower() or age >= 52:
            elements.append(f'''
              <!-- Barba Completa Tradicional -->
              <path d="M 32 46 Q 30 68 50 72 Q 70 68 68 46 Q 60 52 50 52 Q 40 52 32 46 Z" fill="{hair_color}" stroke="#1e293b" stroke-width="1"/>
              <!-- Bigote -->
              <path d="M 41 52 Q 50 50 50 54 Q 50 50 59 52 Q 50 58 41 52 Z" fill="{hair_color}"/>
            ''')
        else:
            elements.append(f'''
              <!-- Bigote o Perilla Fina -->
              <path d="M 42 53 Q 50 51 50 54 Q 50 51 58 53 Q 50 57 42 53 Z" fill="{hair_color}"/>
              <path d="M 46 59 Q 50 64 54 59 Z" fill="{hair_color}"/>
            ''')

    # Cabello y Peinado
    if gender == "Femenino":
        hair_style_seed = seed % 3
        if hair_style_seed == 0:
            # Pelo recogido con mechones
            elements.append(f'''
              <path d="M 28 38 C 24 16 76 16 72 38 C 66 22 34 22 28 38 Z" fill="{hair_color}"/>
              <path d="M 28 36 C 26 48 28 58 32 62 C 34 52 32 42 32 36 Z" fill="{hair_color}"/>
              <path d="M 72 36 C 74 48 72 58 68 62 C 66 52 68 42 68 36 Z" fill="{hair_color}"/>
              <circle cx="50" cy="18" r="9" fill="{hair_color}"/>
            ''')
        elif hair_style_seed == 1:
            # Melena con trenza / caída natural
            elements.append(f'''
              <path d="M 28 38 C 24 16 76 16 72 38 C 66 22 34 22 28 38 Z" fill="{hair_color}"/>
              <path d="M 26 38 C 22 55 24 72 32 78 C 34 68 30 52 32 38 Z" fill="{hair_color}"/>
              <path d="M 74 38 C 78 55 76 72 68 78 C 66 68 70 52 68 38 Z" fill="{hair_color}"/>
            ''')
        else:
            # Cabello con diadema
            elements.append(f'''
              <path d="M 28 38 C 24 16 76 16 72 38 C 66 22 34 22 28 38 Z" fill="{hair_color}"/>
              <path d="M 28 30 Q 50 20 72 30" stroke="#f59e0b" stroke-width="3" fill="none"/>
            ''')
    else:
        # Cabello masculino
        if is_cook_baker:
            elements.append(f'''
              <!-- Cabello bajo el gorro -->
              <path d="M 28 36 Q 30 46 28 50 M 72 36 Q 70 46 72 50" stroke="{hair_color}" stroke-width="3" fill="none"/>
            ''')
        elif age >= 55:
            # Entradas / Cabello maduro
            elements.append(f'''
              <path d="M 28 35 C 26 22 38 20 42 26 C 45 32 55 32 58 26 C 62 20 74 22 72 35 C 76 46 72 52 70 54 M 28 35 C 24 46 28 52 30 54" fill="{hair_color}"/>
            ''')
        else:
            elements.append(f'''
              <!-- Pelo corto / mechón natural -->
              <path d="M 28 36 C 26 18 74 18 72 36 C 66 24 54 22 50 25 C 44 22 32 24 28 36 Z" fill="{hair_color}"/>
              <path d="M 29 36 L 27 48 L 31 46 Z" fill="{hair_color}"/>
              <path d="M 71 36 L 73 48 L 69 46 Z" fill="{hair_color}"/>
            ''')

    # Sombreros y Accesorios Emblemáticos
    if is_cook_baker:
        elements.append(f'''
          <!-- Gorro de Panadero / Toque Blanco -->
          <ellipse cx="50" cy="24" rx="22" ry="7" fill="#ffffff" stroke="#cbd5e1" stroke-width="1.5"/>
          <path d="M 30 24 C 28 12 36 6 50 6 C 64 6 72 12 70 24 Z" fill="#ffffff" stroke="#cbd5e1" stroke-width="1.5"/>
          <line x1="42" y1="9" x2="42" y2="22" stroke="#e2e8f0" stroke-width="1"/>
          <line x1="50" y1="8" x2="50" y2="22" stroke="#e2e8f0" stroke-width="1"/>
          <line x1="58" y1="9" x2="58" y2="22" stroke="#e2e8f0" stroke-width="1"/>
        ''')
    elif is_courtesan:
        if "madame" in role:
            elements.append(f'''
              <!-- Peinado Alto Señorial con Peineta y Pluma de Avestruz -->
              <ellipse cx="50" cy="20" rx="18" ry="9" fill="{hair_color}"/>
              <path d="M 38 18 Q 50 10 62 18" stroke="#f59e0b" stroke-width="3" fill="none"/>
              <path d="M 58 14 Q 70 2 76 6 Q 70 14 62 16 Z" fill="#f43f5e"/>
            ''')
        else:
            elements.append(f'''
              <!-- Lazo de Seda Carmesí y Pendientes de Perla -->
              <circle cx="28" cy="48" r="2.2" fill="#ffffff" stroke="#cbd5e1" stroke-width="0.8"/>
              <circle cx="72" cy="48" r="2.2" fill="#ffffff" stroke="#cbd5e1" stroke-width="0.8"/>
              <circle cx="50" cy="18" r="8" fill="{hair_color}"/>
              <path d="M 44 18 Q 50 12 56 18 L 60 22 L 40 22 Z" fill="#e11d48"/>
              <!-- Abanico de Plumas Elegante -->
              <path d="M 68 62 Q 80 50 86 64 Z" fill="#f43f5e" opacity="0.9"/>
              <line x1="68" y1="62" x2="86" y2="64" stroke="#f59e0b" stroke-width="1.2"/>
            ''')
    elif is_night_watch:
        elements.append(f'''
          <!-- Capucha / Sombrero de Ala de Sereno Nocturno -->
          <ellipse cx="50" cy="25" rx="24" ry="5" fill="#0f172a" stroke="#1e293b" stroke-width="1.2"/>
          <path d="M 30 25 C 32 14 68 14 70 25 Z" fill="#1e293b"/>
        ''')
    elif is_guard:
        elements.append(f'''
          <!-- Casco de Acero con Penacho -->
          <path d="M 28 30 C 28 14 72 14 72 30 L 74 34 L 26 34 Z" fill="#64748b" stroke="#334155" stroke-width="1.5"/>
          <path d="M 48 8 Q 50 4 52 8 L 52 20 L 48 20 Z" fill="#ef4444"/>
          <rect x="47" y="28" width="6" height="10" fill="#94a3b8"/>
        ''')
    elif is_sailor:
        elements.append(f'''
          <!-- Gorro de Lana Marinero / Boina -->
          <path d="M 26 28 C 30 15 70 15 74 28 Z" fill="#1e3a8a" stroke="#172554" stroke-width="1.5"/>
          <rect x="25" y="27" width="50" height="5" rx="2" fill="#1d4ed8"/>
        ''')
    elif is_scholar:
        elements.append(f'''
          <!-- Lentes / Monóculo Erudito -->
          <circle cx="41.5" cy="40" r="4.5" fill="none" stroke="#f59e0b" stroke-width="1.3"/>
          <circle cx="58.5" cy="40" r="4.5" fill="none" stroke="#f59e0b" stroke-width="1.3"/>
          <path d="M 46 40 L 54 40" stroke="#f59e0b" stroke-width="1.3"/>
        ''')
    elif is_priest:
        elements.append(f'''
          <!-- Tiara Solar del Alba -->
          <path d="M 32 25 Q 50 16 68 25" stroke="#f59e0b" stroke-width="2.5" fill="none"/>
          <circle cx="50" cy="18" r="3.5" fill="#fef08a" stroke="#d97706" stroke-width="1"/>
        ''')
    elif is_bard:
        elements.append(f'''
          <!-- Boina con Pluma de Trovador -->
          <path d="M 28 26 C 26 12 70 12 74 22 C 76 28 40 28 28 26 Z" fill="#7c3aed" stroke="#5b21b6" stroke-width="1.5"/>
          <path d="M 68 18 Q 80 4 84 2 Q 78 12 70 22 Z" fill="#f59e0b"/>
        ''')

    elements.append('</g>')
    elements_str = "".join(elements)
    
    return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 100 100" width="{size}" height="{size}">{elements_str}</svg>'


def generate_location_badge_svg(location: Dict[str, Any], size: int = 36) -> str:
    """Genera una viñeta/miniatura SVG temática y de alta calidad para cualquier sala o localización."""
    loc_id = str(location.get("id", "plaza_valle")).lower()
    size = max(16, min(512, int(size)))
    region = str(location.get("region", "valle")).lower()

    seed = _hash_seed(loc_id)
    bg_id = _safe_svg_token("bg", seed)
    clip_id = _safe_svg_token("c", seed)
    
    # 1. Paletas por Bioma
    biome_themes = {
        "valle": ("#065f46", "#10b981", "#34d399", "#fef3c7"),
        "cantera": ("#334155", "#64748b", "#94a3b8", "#cbd5e1"),
        "granja": ("#854d0e", "#ca8a04", "#eab308", "#fef08a"),
        "bosque": ("#064e3b", "#059669", "#10b981", "#a7f3d0"),
        "lago": ("#155e75", "#0891b2", "#06b6d4", "#cffafe"),
        "costa": ("#1e3a8a", "#2563eb", "#3b82f6", "#bfdbfe"),
        "montana": ("#0f172a", "#38bdf8", "#7dd3fc", "#ffffff"),
        "pantano": ("#365314", "#65a30d", "#84cc16", "#d9f99d"),
        "desierto": ("#9a3412", "#d97706", "#f59e0b", "#fde68a"),
        "volcan": ("#450a0a", "#dc2626", "#ef4444", "#fca5a5"),
        "subterraneo": ("#3b0764", "#9333ea", "#a855f7", "#e9d5ff"),
        "isla": ("#075985", "#0284c7", "#38bdf8", "#e0f2fe"),
        "fiordos": ("#164e63", "#06b6d4", "#22d3ee", "#e0f2fe"),
        "tundra": ("#134e4a", "#0d9488", "#14b8a6", "#ccfbf1"),
        "monolitos": ("#4c1d95", "#7c3aed", "#8b5cf6", "#ddd6fe"),
        "estepa": ("#3f6212", "#65a30d", "#84cc16", "#ecfccb"),
        "canon": ("#7c2d12", "#ea580c", "#f97316", "#ffedd5"),
        "ceniza": ("#18181b", "#52525b", "#71717a", "#d4d4d8"),
        "delta": ("#115e59", "#0d9488", "#14b8a6", "#99f6e4"),
        "selva": ("#14532d", "#16a34a", "#22c55e", "#bbf7d0")
    }
    
    bg_dark, primary_col, accent_col, light_col = biome_themes.get(region, ("#1e293b", "#3b82f6", "#60a5fa", "#ffffff"))
    
    # Silueta temática del icono según el ID y nombre de la sala
    badge_inner = []
    
    # Fondo con degradado
    badge_inner.append(f'''
      <defs>
        <linearGradient id="{bg_id}" x1="0%" y1="0%" x2="100%" y2="100%">
          <stop offset="0%" stop-color="{bg_dark}"/>
          <stop offset="100%" stop-color="#050a14"/>
        </linearGradient>
        <clipPath id="{clip_id}">
          <rect x="0" y="0" width="100" height="100" rx="18"/>
        </clipPath>
      </defs>
      <rect width="100" height="100" rx="18" fill="url(#{bg_id})" stroke="{primary_col}" stroke-width="3"/>
      <g clip-path="url(#{clip_id})">
    ''')

    if any(k in loc_id for k in ["meretriz", "damas"]):
        badge_inner.append(f'''
          <!-- Caserón Señorial de las Damas con Farolillos Carmesí -->
          <path d="M 15 95 L 15 48 L 50 18 L 85 48 L 85 95 Z" fill="#4c0519" stroke="#9f1239" stroke-width="2"/>
          <path d="M 10 48 L 50 14 L 90 48 L 84 54 L 50 24 L 16 54 Z" fill="#881337"/>
          <rect x="32" y="44" width="36" height="18" rx="2" fill="#1e1b4b" stroke="#f59e0b" stroke-width="1.5"/>
          <line x1="36" y1="44" x2="36" y2="62" stroke="#f59e0b" stroke-width="1"/>
          <line x1="44" y1="44" x2="44" y2="62" stroke="#f59e0b" stroke-width="1"/>
          <line x1="56" y1="44" x2="56" y2="62" stroke="#f59e0b" stroke-width="1"/>
          <line x1="64" y1="44" x2="64" y2="62" stroke="#f59e0b" stroke-width="1"/>
          <rect x="36" y="70" width="28" height="25" rx="3" fill="#831843" stroke="#f59e0b" stroke-width="1.5"/>
          <circle cx="24" cy="62" r="5" fill="#f43f5e"/>
          <circle cx="24" cy="62" r="10" fill="#f43f5e" opacity="0.3"/>
          <circle cx="76" cy="62" r="5" fill="#f43f5e"/>
          <circle cx="76" cy="62" r="10" fill="#f43f5e" opacity="0.3"/>
          <circle cx="50" cy="32" r="4" fill="#e11d48"/>
          <circle cx="50" cy="32" r="2" fill="#fef08a"/>
        ''')
    elif any(k in loc_id for k in ["taberna", "posada", "albergue", "caravasar", "comedor"]):
        # Taberna: Chimenea, jarra humeante, tejado a dos aguas y fuego
        badge_inner.append(f'''
          <!-- Fachada de Taberna y Fuego de Hogar -->
          <path d="M 15 95 L 15 50 L 50 20 L 85 50 L 85 95 Z" fill="#292524" stroke="#78350f" stroke-width="2"/>
          <path d="M 8 50 L 50 14 L 92 50 L 85 56 L 50 24 L 15 56 Z" fill="#991b1b"/>
          <rect x="62" y="24" width="12" height="24" fill="#57534e" stroke="#292524"/>
          <path d="M 68 20 Q 72 12 70 6" stroke="#e2e8f0" stroke-width="2" fill="none" opacity="0.7"/>
          <rect x="38" y="65" width="24" height="30" rx="4" fill="#451a03" stroke="#f59e0b" stroke-width="1.5"/>
          <circle cx="56" cy="80" r="2" fill="#f59e0b"/>
          <!-- Ventana con lumbre cálida -->
          <rect x="24" y="60" width="16" height="16" rx="2" fill="#f59e0b" stroke="#78350f" stroke-width="1.2"/>
          <line x1="32" y1="60" x2="32" y2="76" stroke="#78350f" stroke-width="1"/>
          <line x1="24" y1="68" x2="40" y2="68" stroke="#78350f" stroke-width="1"/>
          <!-- Resplandor -->
          <circle cx="32" cy="68" r="14" fill="#fbbf24" opacity="0.25"/>
        ''')
    elif any(k in loc_id for k in ["plaza", "mercado", "lonja", "zoco"]):
        # Plaza / Mercado: Fuente comunal y toldos comerciales
        badge_inner.append(f'''
          <path d="M 0 100 L 0 75 Q 50 68 100 75 L 100 100 Z" fill="#334155"/>
          <!-- Pila de fuente comunal -->
          <ellipse cx="50" cy="82" rx="30" ry="10" fill="#1e293b" stroke="#64748b" stroke-width="2"/>
          <ellipse cx="50" cy="80" rx="26" ry="7" fill="#0284c7"/>
          <rect x="47" y="55" width="6" height="26" fill="#94a3b8"/>
          <ellipse cx="50" cy="55" rx="14" ry="5" fill="#64748b"/>
          <path d="M 50 55 Q 42 42 45 35 Q 50 42 50 55" fill="#38bdf8" opacity="0.8"/>
          <path d="M 50 55 Q 58 42 55 35 Q 50 42 50 55" fill="#38bdf8" opacity="0.8"/>
          <!-- Banderolas -->
          <path d="M 10 30 Q 50 38 90 30" stroke="#f59e0b" stroke-width="1.5" fill="none"/>
          <polygon points="20,32 30,34 25,44" fill="#ef4444"/>
          <polygon points="40,35 50,36 45,46" fill="#3b82f6"/>
          <polygon points="60,35 70,34 65,45" fill="#10b981"/>
          <polygon points="78,33 88,30 83,42" fill="#f59e0b"/>
        ''')
    elif any(k in loc_id for k in ["tahona", "horno", "molino"]):
        # Tahona / Molino: Aspas de molino o espigas con pala de horno
        badge_inner.append(f'''
          <path d="M 30 95 L 35 45 L 65 45 L 70 95 Z" fill="#f8fafc" stroke="#cbd5e1" stroke-width="2"/>
          <polygon points="50,25 32,45 68,45" fill="#991b1b"/>
          <!-- Aspas -->
          <line x1="50" y1="36" x2="16" y2="18" stroke="#78350f" stroke-width="3"/>
          <line x1="50" y1="36" x2="84" y2="54" stroke="#78350f" stroke-width="3"/>
          <line x1="50" y1="36" x2="68" y2="4" stroke="#78350f" stroke-width="3"/>
          <line x1="50" y1="36" x2="32" y2="68" stroke="#78350f" stroke-width="3"/>
          <circle cx="50" cy="36" r="4" fill="#f59e0b"/>
          <!-- Gavillas de trigo doradas -->
          <path d="M 18 95 Q 26 80 32 95 M 82 95 Q 74 80 68 95" stroke="#f59e0b" stroke-width="2.5" fill="none"/>
        ''')
    elif any(k in loc_id for k in ["mina", "cantera", "socavon", "galeria"]):
        # Mina / Cantera: Corte de roca, viga de entibado y vagoneta
        badge_inner.append(f'''
          <path d="M 0 100 L 0 35 L 30 15 L 70 20 L 100 40 L 100 100 Z" fill="#1e293b"/>
          <!-- Entrada a la galería -->
          <path d="M 28 95 L 28 50 Q 50 35 72 50 L 72 95 Z" fill="#000000" stroke="#78350f" stroke-width="3"/>
          <line x1="28" y1="52" x2="72" y2="52" stroke="#b45309" stroke-width="3"/>
          <!-- Pico de minero -->
          <line x1="42" y1="88" x2="65" y2="65" stroke="#78350f" stroke-width="2.5"/>
          <path d="M 58 60 Q 66 64 72 72" stroke="#94a3b8" stroke-width="3.5" fill="none"/>
          <!-- Resplandor de gema -->
          <polygon points="50,70 54,75 50,80 46,75" fill="#38bdf8"/>
        ''')
    elif any(k in loc_id for k in ["templo", "santuario", "monolito", "ermita"]):
        # Templo / Santuario: Arcos sagrados y haz de luz celestial
        badge_inner.append(f'''
          <path d="M 15 95 L 15 45 L 50 15 L 85 45 L 85 95 Z" fill="#1e293b" stroke="#64748b" stroke-width="1.5"/>
          <path d="M 40 95 L 40 55 Q 50 42 60 55 L 60 95 Z" fill="#fef08a" opacity="0.3"/>
          <path d="M 40 95 L 40 55 Q 50 42 60 55 L 60 95 Z" stroke="#f59e0b" stroke-width="2" fill="none"/>
          <!-- Luz cenital -->
          <polygon points="50,15 32,95 68,95" fill="#fef3c7" opacity="0.15"/>
          <!-- Sol / Cruz del Alba -->
          <circle cx="50" cy="32" r="5" fill="#f59e0b"/>
          <line x1="50" y1="22" x2="50" y2="42" stroke="#f59e0b" stroke-width="1.5"/>
          <line x1="40" y1="32" x2="60" y2="32" stroke="#f59e0b" stroke-width="1.5"/>
        ''')
    elif any(k in loc_id for k in ["puerto", "muelle", "astillero", "embarcadero", "faro", "drakkar"]):
        # Puerto / Costa: Torre de faro o proa de barco y olas
        badge_inner.append(f'''
          <!-- Mar con oleaje -->
          <path d="M 0 100 L 0 65 Q 25 60 50 65 Q 75 70 100 65 L 100 100 Z" fill="#0284c7"/>
          <path d="M 0 78 Q 25 72 50 78 Q 75 84 100 78" stroke="#38bdf8" stroke-width="1.8" fill="none"/>
          <!-- Torre de faro -->
          <polygon points="44,22 56,22 60,75 40,75" fill="#f8fafc" stroke="#dc2626" stroke-width="2"/>
          <polygon points="46,14 54,14 56,22 44,22" fill="#1e293b"/>
          <circle cx="50" cy="18" r="3" fill="#fef08a"/>
          <!-- Haz de luz -->
          <polygon points="50,18 100,5 100,35" fill="#fef08a" opacity="0.35"/>
          <polygon points="50,18 0,5 0,35" fill="#fef08a" opacity="0.35"/>
        ''')
    elif any(k in loc_id for k in ["forja", "fundicion", "herrer"]):
        # Fragua / Herrería: Yunque y chispas incandescentes
        badge_inner.append(f'''
          <!-- Yunque pesado -->
          <path d="M 22 55 L 78 55 L 72 65 L 62 65 L 64 85 L 72 90 L 72 95 L 28 95 L 28 90 L 36 85 L 38 65 L 28 65 Z" fill="#475569" stroke="#1e293b" stroke-width="2"/>
          <!-- Hierro candente sobre el yunque -->
          <rect x="42" y="50" width="16" height="5" rx="1" fill="#ef4444" stroke="#f97316" stroke-width="1"/>
          <!-- Chispas -->
          <circle cx="38" cy="42" r="1.5" fill="#fbbf24"/>
          <circle cx="50" cy="38" r="2" fill="#f59e0b"/>
          <circle cx="62" cy="44" r="1.5" fill="#ef4444"/>
          <line x1="50" y1="50" x2="48" y2="35" stroke="#fef08a" stroke-width="1"/>
        ''')
    elif any(k in loc_id for k in ["casa", "chalet", "palafito", "cabaña", "refugio", "vivienda"]):
        # Casa residencial / Hogar familiar
        badge_inner.append(f'''
          <!-- Caserío con chimenea humeante -->
          <path d="M 20 95 L 20 55 L 50 28 L 80 55 L 80 95 Z" fill="#334155" stroke="#1e293b" stroke-width="2"/>
          <path d="M 14 55 L 50 22 L 86 55 L 80 60 L 50 32 L 20 60 Z" fill="#b45309"/>
          <rect x="62" y="30" width="8" height="18" fill="#57534e"/>
          <path d="M 66 28 Q 70 18 68 10" stroke="#cbd5e1" stroke-width="1.8" fill="none" opacity="0.6"/>
          <!-- Puerta -->
          <rect x="42" y="70" width="16" height="25" rx="2" fill="#78350f" stroke="#451a03"/>
          <circle cx="54" cy="82" r="1.5" fill="#f59e0b"/>
          <!-- Ventana cálida -->
          <rect x="28" y="65" width="10" height="10" rx="1" fill="#fef08a" stroke="#78350f"/>
        ''')
    else:
        # Paisaje genérico del Bioma (colinas, picos o árboles)
        badge_inner.append(f'''
          <!-- Relieve representativo -->
          <path d="M 0 100 L 0 65 Q 25 50 50 68 Q 75 80 100 60 L 100 100 Z" fill="{primary_col}"/>
          <circle cx="75" cy="28" r="12" fill="{accent_col}" opacity="0.8"/>
          <!-- Icono heráldico centrado -->
          <circle cx="50" cy="55" r="16" fill="rgba(15, 23, 42, 0.75)" stroke="{light_col}" stroke-width="1.5"/>
          <circle cx="50" cy="55" r="8" fill="{accent_col}"/>
        ''')

    badge_inner.append('</g>')
    inner_str = "".join(badge_inner)
    
    return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 100 100" width="{size}" height="{size}">{inner_str}</svg>'
