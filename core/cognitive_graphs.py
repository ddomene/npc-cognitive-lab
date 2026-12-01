"""
Módulo de Grafos Cognitivos Avanzados (core/cognitive_graphs.py) - Versión 27.
Proporciona el salto cuantitativo en la arquitectura neuro-cognitiva de los NPCs:
1. Grafo Epistémico Semántico: Red de certezas ontológicas (Literatura, Empírico, Linaje, Territorial, Social, Epifanía).
2. Grafo Causal Episódico: Memoria vivencial continua, valencia afectiva y reflexiones abstractas inducidas de Sistema 2 (Generative Agents style).
3. Matriz Modular de Arquitectura Cognitiva: Desglose en 8 capas con telemetría de bytes, tokens y saliencia.
4. Curva de Trayectoria de Agencia: Registro temporal de dominancia (libre albedrío), afecto y memoria.
"""
from typing import Dict, List, Any, Optional

class CognitiveGraphGenerator:
    """Generador de topologías cognitivas profundas y vivenciales para los 50 NPCs de Aethelgard."""

    BIOME_RESOURCES = {
        "valle": "trigo blanco, centeno, agua de manantial dulce y madera de roble",
        "cantera": "sillares de granito gris, cuarzo lechoso, mena de hierro y caliza",
        "granja": "gavillas de trigo dorado, cebada de maduración tardía, mulas de carga y hortalizas",
        "bosque": "madera de roble milenario, resinas aromáticas, miel silvestre y raíces medicinales",
        "lago": "aguas fluviales tranquilas, juncos trenzados, truchas de río y anguilas plateadas",
        "costa": "salazones de arenque, sal marina pura, brea naval y fletes de ultramar",
        "montana": "hielo perenne, bloques de pizarra alpina, pieles de íbice y vientos glaciares",
        "pantano": "bloques de turba combustible, musgo de marisma, ungüentos y sauces sumergidos",
        "desierto": "arena de sílice pura, perlas de vidrio soplado, mirra y especias caravaneras",
        "volcan": "lingotes de acero al carbono, escoria de obsidiana, crisoles térmicos y azufre",
        "subterraneo": "cristales de amatista bioluminiscente, esporas de caverna y vetas de plata",
        "isla": "conchas de nácar, maderas flotantes, arena fina y brisa marina de coral",
        # 8 Nuevos Biomas
        "fiordos": "madera de pino negro, aceite de ballena, arpones de hueso y pieles de foca",
        "tundra": "pieles de reno, madera de abeto escarchado, carne seca y grasa polar",
        "monolitos": "tablillas de granito rúnico, cuarzo violeta telúrico, pergaminos de astronomía y campanas de bronce",
        "estepa": "fieltro de lana pura, corceles veloces, hierbas de estepa y arneses de plata",
        "canon": "arcilla roja de alfarería, tejas escarlatas, maromas de cáñamo y agua de aljibe",
        "ceniza": "bloques de basalto negro, carbón mineral puro, polvo de azufre y obsidiana volcánica",
        "delta": "cangrejos de estero, junco trenzado de marisma, salazón ahumada y madera flotante",
        "selva": "orquídeas medicinales, lianas resistentes, resinas tropicales y piedras de templo antiguo"
    }

    @classmethod
    def build_epistemic_graph(cls, npc_profile: Dict[str, Any]) -> Dict[str, Any]:
        name = npc_profile.get("name", "Habitante")
        role = npc_profile.get("role", "Oficio")
        family = npc_profile.get("family", "Gremio Libre")
        values = npc_profile.get("values", ["Trabajo honesto", "Solidaridad"])
        hobby = npc_profile.get("hobby", "Artesanía")
        longing = npc_profile.get("existential_longing", "Vivir con rectitud en Aethelgard.")
        residence = npc_profile.get("residence_id", "valle")
        workplace = npc_profile.get("workplace_id", "valle")

        # Determinar bioma de trabajo
        biome_key = "valle"
        for b_name in cls.BIOME_RESOURCES:
            if b_name in workplace.lower() or b_name in residence.lower():
                biome_key = b_name
                break
        res_info = cls.BIOME_RESOURCES.get(biome_key, "materias primas nobles")

        nodes = []
        edges = []

        # 1. Principio Rector del Oficio (Empírico Central)
        k1 = f"k_{name.lower()}_maestria"
        nodes.append({
            "id": k1,
            "label": f"Maestría en {role}",
            "insight": f"La excelencia en el oficio de {role} se cimienta en: '{values[0] if values else 'constancia'}'. Sin disciplina y paciencia, cualquier obra se degrada.",
            "provenance": "empirical",
            "provenance_label": "Práctica Empírica Cotidiana",
            "confidence": 0.95,
            "weight": 1.0,
            "category": "core_mastery",
            "category_label": "Maestría de Oficio",
            "tags": [role.lower(), "oficio", "tecnica", "maestria"]
        })

        # 2. Fundamento Teórico y Doctrina Clásica (Literatura / Tratado)
        k2 = f"k_{name.lower()}_doctrina"
        nodes.append({
            "id": k2,
            "label": f"Tratado Canónico de {role.split()[0]}",
            "insight": f"Los pergaminos gremiales de Aethelgard recogen que la transformación de las materias exige respetar sus tiempos moleculares y ciclos naturales.",
            "provenance": "literature",
            "provenance_label": "Tratados & Crónicas de Gremio",
            "confidence": 0.89,
            "weight": 0.85,
            "category": "theory",
            "category_label": "Tratados & Doctrina",
            "tags": ["literatura", "tratado", "gremio", "historia"]
        })
        edges.append({
            "source": k2, "target": k1, "relation": "fundamenta_practica",
            "label": "Aplica en práctica", "strength": 0.85
        })

        # 3. Herencia y Deontología Familiar (Mentor / Linaje)
        k3 = f"k_{name.lower()}_linaje"
        nodes.append({
            "id": k3,
            "label": f"Herencia Moral de {family}",
            "insight": f"En el clan {family}, la palabra empeñada es sagrada: ningún miembro del clan prospera si sus vecinos sufren desamparo.",
            "provenance": "mentor",
            "provenance_label": "Transmisión de Linaje y Familia",
            "confidence": 0.97,
            "weight": 0.92,
            "category": "family_heritage",
            "category_label": "Linaje & Familia",
            "tags": ["familia", "linaje", "valores", "deontologia"]
        })
        edges.append({
            "source": k3, "target": k1, "relation": "guia_moral",
            "label": "Guía moral", "strength": 0.92
        })

        # 4. Geografía Territorial & Recursos del Bioma (Empírico / Territorial)
        k4 = f"k_{name.lower()}_territorio"
        nodes.append({
            "id": k4,
            "label": f"Recursos de {biome_key.capitalize()}",
            "insight": f"Conoce al dedillo la geografía y ciclos de {biome_key}: los mejores rendimientos dependen de abastecerse de {res_info}.",
            "provenance": "empirical",
            "provenance_label": "Conocimiento Territorial",
            "confidence": 0.91,
            "weight": 0.80,
            "category": "territory_biome",
            "category_label": "Geografía & Territorio",
            "tags": [biome_key, "territorio", "recursos", "abastecimiento"]
        })
        edges.append({
            "source": k4, "target": k1, "relation": "suministra_taller",
            "label": "Abastece taller", "strength": 0.78
        })

        # 5. Ocio Creativo & Perspectiva Contemplativa (Afición)
        k5 = f"k_{name.lower()}_aficion"
        nodes.append({
            "id": k5,
            "label": f"Práctica de {hobby[:22]}",
            "insight": f"Dedicar horas serenas a {hobby.lower()} renueva su espíritu, previniendo el embotamiento mental y aguzando la paciencia.",
            "provenance": "empirical",
            "provenance_label": "Práctica Contemplativa / Ocio",
            "confidence": 0.84,
            "weight": 0.75,
            "category": "leisure_nature",
            "category_label": "Ocio & Serenidad",
            "tags": ["ocio", "aficion", "mente", "equilibrio"]
        })
        edges.append({
            "source": k1, "target": k5, "relation": "complemento_vital",
            "label": "Equilibrio anímico", "strength": 0.70
        })

        # 6. Alerta Social & Economía de la Ciudadela (Social / Rumores)
        k6 = f"k_{name.lower()}_social"
        nodes.append({
            "id": k6,
            "label": "Dinámica Económica y Alianzas",
            "insight": "Las presiones tributarias de Julian y las deudas con la aduana exigen mantenerse vigilante; la unión entre artesanos y jornaleros es la única defensa.",
            "provenance": "social",
            "provenance_label": "Intercambio Social & Rumores",
            "confidence": 0.78,
            "weight": 0.82,
            "category": "social_awareness",
            "category_label": "Dinámica Social & Comercio",
            "tags": ["sociedad", "economia", "aduana", "solidaridad"]
        })
        edges.append({
            "source": k3, "target": k6, "relation": "solidaridad_clan",
            "label": "Defensa mutua", "strength": 0.75
        })
        edges.append({
            "source": k6, "target": k1, "relation": "fija_precios",
            "label": "Comercio justo", "strength": 0.68
        })

        # 7. Secreto de Taller / Técnica Avanzada (Empírico Especializado)
        k7 = f"k_{name.lower()}_secreto"
        nodes.append({
            "id": k7,
            "label": f"Técnica Especial de {role.split()[0]}",
            "insight": f"Guarda una técnica refinada tras años de ensayos: el ajuste fino de la temperatura y la textura antes de dar la pieza o labor por concluida.",
            "provenance": "empirical",
            "provenance_label": "Secreto de Taller",
            "confidence": 0.93,
            "weight": 0.88,
            "category": "craft_secret",
            "category_label": "Técnica Especializada",
            "tags": ["secreto", "tecnica", "calidad", "artesania"]
        })
        edges.append({
            "source": k1, "target": k7, "relation": "perfecciona_obra",
            "label": "Ventaja técnica", "strength": 0.88
        })

        # 8. Convicción Existencial & Sistema 2 (Epifanía Filosófica)
        k8 = f"k_{name.lower()}_existencial"
        nodes.append({
            "id": k8,
            "label": "Convicción Existencial Profunda",
            "insight": f"'{longing}' Comprende que su vida no es un guion pasivo: cada decisión libre consolida su dignidad en el mundo.",
            "provenance": "epiphany",
            "provenance_label": "Reflexión Existencial (Sistema 2)",
            "confidence": 0.98,
            "weight": 0.95,
            "category": "existential_purpose",
            "category_label": "Filosofía & Sentido",
            "tags": ["existencial", "agencia", "libertad", "sentido"]
        })
        edges.append({
            "source": k1, "target": k8, "relation": "orienta_vida",
            "label": "Sentido vital", "strength": 0.95
        })
        edges.append({
            "source": k8, "target": k3, "relation": "honra_clan",
            "label": "Trascendencia", "strength": 0.80
        })

        return {
            "agent_name": name,
            "nodes": nodes,
            "edges": edges,
            "total_nodes": len(nodes),
            "total_edges": len(edges),
            "avg_confidence": round(sum(n["confidence"] for n in nodes) / len(nodes), 2)
        }

    @classmethod
    def build_episodic_experience_graph(cls, npc_profile: Dict[str, Any], current_tick: int = 0) -> Dict[str, Any]:
        name = npc_profile.get("name", "Habitante")
        role = npc_profile.get("role", "Oficio")
        hobby = npc_profile.get("hobby", "Artesanía")
        values = npc_profile.get("values", ["Trabajo honesto"])
        family = npc_profile.get("family", "Gremio Libre")

        events = [
            {
                "id": f"ep_{name.lower()}_01",
                "tick": max(0, current_tick - 55),
                "title": f"Traspaso de Maestría en {family}",
                "event_text": f"En el taller de {role.lower()}, los mayores del clan examinaron sus primeras obras en solitario bajo estricta mirada crítica.",
                "location": npc_profile.get("workplace_id", "valle"),
                "emotional_valence": 0.55,
                "importance": 8.0,
                "reflection_generated": "Comprendió que la maestría no se improvisa: la aprobación de los veteranos se gana con humildad y sudor.",
                "memory_layer": "consolidated_permanent",
                "impact_on_pad": {"delta_pleasure": +0.20, "delta_arousal": -0.10, "delta_dominance": +0.15},
                "linked_concept": f"k_{name.lower()}_linaje"
            },
            {
                "id": f"ep_{name.lower()}_02",
                "tick": max(0, current_tick - 40),
                "title": "Tensión Arancelaria y Presión de Aduanas",
                "event_text": "Julian y los tasadores portuarios intentaron imponer una tasa abusiva al acarreo de materias primas procedentes de la costa.",
                "location": "almacenes_aduaneros",
                "emotional_valence": -0.45,
                "importance": 8.5,
                "reflection_generated": "La codicia especulativa asfixia a los artesanos; ceder una vez ante la usura abre la puerta a la servidumbre.",
                "memory_layer": "consolidated_permanent",
                "impact_on_pad": {"delta_pleasure": -0.25, "delta_arousal": +0.30, "delta_dominance": +0.20},
                "linked_concept": f"k_{name.lower()}_social"
            },
            {
                "id": f"ep_{name.lower()}_03",
                "tick": max(0, current_tick - 26),
                "title": "Asamblea y Alianza en Taberna El Roble",
                "event_text": "Reunión comunal al calor del fuego de Valia para fijar precios de solidaridad vecinal y resistir la carestía del grano.",
                "location": "taberna_el_roble",
                "emotional_valence": 0.65,
                "importance": 7.5,
                "reflection_generated": "Ningún artesano sobrevive aislado; el pacto de apoyo mutuo en la posada es más fuerte que cualquier decreto fiscal.",
                "memory_layer": "consolidated_permanent",
                "impact_on_pad": {"delta_pleasure": +0.30, "delta_arousal": -0.15, "delta_dominance": +0.10},
                "linked_concept": f"k_{name.lower()}_maestria"
            },
            {
                "id": f"ep_{name.lower()}_04",
                "tick": max(0, current_tick - 14),
                "title": "Superación de Fallo Crítico en Taller",
                "event_text": "Un lote entero de producción amenazaba con echarse a perder por un cambio brusco de humedad en el entorno de trabajo.",
                "location": npc_profile.get("workplace_id", "valle"),
                "emotional_valence": -0.20,
                "importance": 7.0,
                "reflection_generated": "Adaptar el protocolo a tiempo salvó el taller; los errores imprevistos son los mejores maestros del artesano.",
                "memory_layer": "working_episodic",
                "impact_on_pad": {"delta_pleasure": +0.10, "delta_arousal": +0.15, "delta_dominance": +0.15},
                "linked_concept": f"k_{name.lower()}_secreto"
            },
            {
                "id": f"ep_{name.lower()}_05",
                "tick": max(0, current_tick - 5),
                "title": f"Tarde Contemplativa dedicada a {hobby[:20]}",
                "event_text": f"{name} se apartó del bullicio del pueblo para sumergirse en {hobby.lower()}, encontrando serenidad bajo el cielo abierto.",
                "location": npc_profile.get("residence_id", "valle"),
                "emotional_valence": 0.50,
                "importance": 6.0,
                "reflection_generated": "El sosiego en la naturaleza no es tiempo perdido; devuelve la lucidez necesaria para no dejarse arrastrar por las prisas ajenas.",
                "memory_layer": "working_episodic",
                "impact_on_pad": {"delta_pleasure": +0.25, "delta_arousal": -0.20, "delta_dominance": +0.05},
                "linked_concept": f"k_{name.lower()}_aficion"
            },
            {
                "id": f"ep_{name.lower()}_06",
                "tick": current_tick,
                "title": "Despertar de Conciencia & Agencia Libre",
                "event_text": f"Observando el continuo trajín de viajeros y forasteros, {name} reafirma su determinación de actuar como dueño de sus actos.",
                "location": npc_profile.get("current_location", "valle"),
                "emotional_valence": 0.60,
                "importance": 9.0,
                "reflection_generated": "Mi dignidad no se arrienda ni se compra; cada respuesta que doy forja el destino de Aethelgard.",
                "memory_layer": "consolidated_permanent",
                "impact_on_pad": {"delta_pleasure": +0.20, "delta_arousal": +0.10, "delta_dominance": +0.25},
                "linked_concept": f"k_{name.lower()}_existencial"
            }
        ]

        # Aristas causales entre vivencias (cadena de maduración)
        edges = [
            {"source": f"ep_{name.lower()}_01", "target": f"ep_{name.lower()}_02", "relation": "contraste_experiencia", "label": "Choque con realidad"},
            {"source": f"ep_{name.lower()}_02", "target": f"ep_{name.lower()}_03", "relation": "respuesta_social", "label": "Búsqueda de amparo"},
            {"source": f"ep_{name.lower()}_03", "target": f"ep_{name.lower()}_04", "relation": "puesta_a_prueba", "label": "Desafío técnico"},
            {"source": f"ep_{name.lower()}_04", "target": f"ep_{name.lower()}_05", "relation": "catarsis_anímica", "label": "Sosiego regenerador"},
            {"source": f"ep_{name.lower()}_05", "target": f"ep_{name.lower()}_06", "relation": "maduracion_agencia", "label": "Epifanía de libertad"}
        ]

        return {
            "agent_name": name,
            "events": events,
            "edges": edges,
            "total_experiences": len(events),
            "retention_rate": "92% recuerdos indelebles / 8% podados en sueño"
        }

    @classmethod
    def build_evolution_trajectory(cls, npc_profile: Dict[str, Any], current_tick: int = 0) -> List[Dict[str, Any]]:
        name = npc_profile.get("name", "Habitante")
        pad = npc_profile.get("pad", {"pleasure": 0.0, "arousal": 0.2, "dominance": 0.0})
        base_p = pad.get("pleasure", 0.2)
        base_a = pad.get("arousal", 0.3)
        base_d = pad.get("dominance", 0.4)

        trajectory = [
            {
                "tick": max(0, current_tick - 50),
                "label": "Tick Inicial (Llegada / Guion Pasivo)",
                "pleasure": round(base_p - 0.15, 2),
                "arousal": round(base_a + 0.10, 2),
                "dominance": round(base_d - 0.25, 2),
                "bytes": 980,
                "tokens": 120,
                "status": "○ En Guion Rutinario"
            },
            {
                "tick": max(0, current_tick - 35),
                "label": "Asimilación Epistémica de Oficio",
                "pleasure": round(base_p, 2),
                "arousal": round(base_a + 0.15, 2),
                "dominance": round(base_d - 0.10, 2),
                "bytes": 1150,
                "tokens": 145,
                "status": "○ Crecimiento Epistémico"
            },
            {
                "tick": max(0, current_tick - 20),
                "label": "Tensión y Adaptación de Tareas",
                "pleasure": round(base_p - 0.10, 2),
                "arousal": round(base_a + 0.25, 2),
                "dominance": round(base_d + 0.05, 2),
                "bytes": 1320,
                "tokens": 168,
                "status": "◐ Auto-Currículo Activo"
            },
            {
                "tick": max(0, current_tick - 8),
                "label": "Síntesis Reflexiva (Sistema 2)",
                "pleasure": round(base_p + 0.10, 2),
                "arousal": round(base_a - 0.05, 2),
                "dominance": round(base_d + 0.15, 2),
                "bytes": 1540,
                "tokens": 195,
                "status": "◐ Reflexión Consolidada"
            },
            {
                "tick": current_tick,
                "label": "Estado Actual Consolidado",
                "pleasure": round(base_p, 2),
                "arousal": round(base_a, 2),
                "dominance": round(base_d, 2),
                "bytes": 1720,
                "tokens": 218,
                "status": "★ Agencia Plena Consolidada"
            }
        ]
        return trajectory

    @classmethod
    def build_cognitive_architecture_matrix(cls, npc_profile: Dict[str, Any]) -> Dict[str, Any]:
        """Desglose granular de las capas cognitivas que integran el cerebro del NPC."""
        return {
            "layers": [
                {
                    "id": "layer_sensorium",
                    "name": "Buffer Sensorial & Memoria de Trabajo",
                    "function": "Captura inmediata de estímulos espaciales, ruido acústico y foco visual.",
                    "bytes": 95,
                    "tokens": 12,
                    "status": "Activo (Tiempo Real)",
                    "color": "#38bdf8"
                },
                {
                    "id": "layer_pad",
                    "name": "Vector Afectivo PAD & FACS Somático",
                    "function": "Mapeo continuo de Placer, Arousal y Dominancia a unidades motoras faciales (Ekman).",
                    "bytes": 140,
                    "tokens": 18,
                    "status": "Dinámico",
                    "color": "#10b981"
                },
                {
                    "id": "layer_homeostasis",
                    "name": "Homeostasis Biológica & Pulsiones (Drives)",
                    "function": "Regulación de energía vital, necesidad social, tedio/curiosidad y autonomía.",
                    "bytes": 110,
                    "tokens": 14,
                    "status": "Homeostático",
                    "color": "#f59e0b"
                },
                {
                    "id": "layer_psyche",
                    "name": "Psique Profunda & Gatillos Fóbicos Inconscientes",
                    "function": "Anhelos existenciales, sueños a largo plazo, miedos racionales y fobias reflejas (S1).",
                    "bytes": 520,
                    "tokens": 68,
                    "status": "Inmutable / Profundo",
                    "color": "#ec4899"
                },
                {
                    "id": "layer_epistemic",
                    "name": "Grafo Epistémico Semántico (Red de Certezas)",
                    "function": "Conceptos consolidados con porcentaje de verosimilitud y procedencia ontológica.",
                    "bytes": 1380,
                    "tokens": 175,
                    "status": "Indexado en Memoria",
                    "color": "#c084fc"
                },
                {
                    "id": "layer_episodic",
                    "name": "Memoria Episódica & Reflexiones Sistema 2",
                    "function": "Flujo continuo de vivencias con valencia emocional y síntesis abstractas reflexivas.",
                    "bytes": 1120,
                    "tokens": 142,
                    "status": "Sintetizado en Sueño",
                    "color": "#06b6d4"
                },
                {
                    "id": "layer_skills",
                    "name": "Biblioteca de Habilidades Procedimentales (Voyager)",
                    "function": "Protocolos de acción paso a paso, maestría operativa y adaptaciones ante fallos.",
                    "bytes": 680,
                    "tokens": 85,
                    "status": "Ejecutable",
                    "color": "#eab308"
                },
                {
                    "id": "layer_tom",
                    "name": "Teoría de la Mente (ToM) & Red Social",
                    "function": "Modelos mentales de segundo orden sobre vecinos, índices de sospecha y moral ledger.",
                    "bytes": 860,
                    "tokens": 110,
                    "status": "Interpersonal",
                    "color": "#f43f5e"
                }
            ],
            "total_bytes": 4905,
            "total_tokens": 624,
            "architecture_framework": "GARP Dual-Tier (Sistema 1 Heurístico + Sistema 2 LLM Local)"
        }
