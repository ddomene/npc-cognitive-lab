"""
Motor de Ingestión de Conocimiento y Aprendizaje Documental (memory/knowledge_ingestion.py).
Sintetiza la literatura de Voyager, Letta (MemFS & Archival Memory), Cognee y SuperLocalMemory 4.0:
- Permite que un NPC "lea" un libro, tratado o manual (de cocina, forja, herboristería, leyes, etc.).
- Descompone el texto en 4 capas de memoria diferenciadas:
  1. Memoria Semántica: Tripletas ontológicas (Sujeto - Predicado - Objeto) y relaciones en el Grafo de Entidades.
  2. Memoria Procedimental: Esquemas de acción ejecutables registrados en la Biblioteca de Habilidades (SkillLibrary).
  3. Memoria Archivística: Texto completo indexado con procedencia, autoría y referencias a capítulos.
  4. Bloques de Memoria Central (Core Memory): Actualización del bloque en contexto con las nuevas competencias.
"""
from typing import Dict, List, Any, Optional, Tuple, Set
import re
import time
from dataclasses import dataclass, field, asdict
from memory.skill_library import ExecutableSkill, SkillStep, SkillLibrary
from memory.cognitive_cortex import VanguardCognitiveCortex

@dataclass
class DocumentSection:
    """Capítulo o pasaje estructurado dentro de un libro o documento."""
    title: str
    content: str
    section_type: str        # 'lore_history', 'recipe_procedure', 'botanical_fact', 'rule_principle'
    extracted_facts: List[Dict[str, str]] = field(default_factory=list)
    extracted_skills: List[str] = field(default_factory=list)


@dataclass
class IngestionResult:
    """Resultado formal del proceso de lectura y asimilación de conocimiento."""
    book_title: str
    author: str
    reader_npc: str
    tick_assimilated: int
    semantic_facts_count: int
    graph_edges_created: int
    skills_acquired: List[str]
    archival_entry_id: str
    core_memory_updated: bool
    summary: str


class KnowledgeIngestionEngine:
    """
    Pipeline de Ingestión y Extracción de Conocimiento para NPCs Autónomos.
    Transforma texto literario no estructurado en representaciones cognitivas utilizables.
    """
    @classmethod
    def ingest_book_or_document(cls, cortex: VanguardCognitiveCortex,
                                book_title: str,
                                author: str,
                                raw_text: str,
                                category: str = "cocina",
                                current_tick: int = 0) -> IngestionResult:
        """
        Lee y asimila un documento completo en el Córtex Cognitivo del NPC.
        """
        reader_name = cortex.agent_name
        timestamp = time.time()

        # 1. Asegurar que el Córtex disponga de la Biblioteca de Habilidades Procedimentales
        if not hasattr(cortex, "skill_library") or cortex.skill_library is None:
            cortex.skill_library = SkillLibrary(owner_name=reader_name)

        # 2. Asegurar que el Córtex disponga de un almacén archivístico de documentos
        if not hasattr(cortex, "archival_documents"):
            cortex.archival_documents = {}

        # 3. Guardar el documento en la Memoria Archivística (Tier 2: Out-of-Context Document Store)
        doc_id = f"doc_{category[:3]}_{abs(hash(book_title)) % 10000:04d}"
        cortex.archival_documents[doc_id] = {
            "doc_id": doc_id,
            "title": book_title,
            "author": author,
            "category": category,
            "raw_text": raw_text,
            "assimilated_tick": current_tick,
            "provenance": "literature",
            "access_count": 0
        }

        # Registrar también una memoria tipo BACKGROUND referenciando la lectura
        cortex.record_memory(
            modality="BACKGROUND",
            content=f"Ha leído y asimilado el tratado '{book_title}' de {author}.",
            tick=current_tick,
            importance=0.80,
            valence=0.35,
            confidence=0.98,
            provenance="literature",
            source_agent=author,
            entities=[reader_name, author, book_title],
            keywords=[book_title.lower(), author.lower(), category.lower(), "libro", "tratado", "lectura"],
            metadata={"book_id": doc_id, "category": category}
        )

        # 4. EXTRACCIÓN SEMÁNTICA (Hechos ontológicos y relaciones de grafo)
        semantic_facts, graph_edges = cls._extract_semantic_triplets(
            raw_text=raw_text,
            book_title=book_title,
            author=author,
            category=category,
            current_tick=current_tick,
            cortex=cortex
        )

        # 5. EXTRACCIÓN PROCEDIMENTAL (Habilidades y esquemas ejecutables estilo Voyager)
        acquired_skills = cls._extract_procedural_skills(
            raw_text=raw_text,
            book_title=book_title,
            category=category,
            current_tick=current_tick,
            cortex=cortex
        )

        # 6. ACTUALIZACIÓN DE MEMORIA CENTRAL (Letta Core Memory Block)
        core_updated = False
        if acquired_skills:
            skill_names = [s.name for s in acquired_skills]
            summary_skills = ", ".join(skill_names)
            update_str = f"Habilidades culinarias/artesanales aprendidas en '{book_title}': {summary_skills}."
            
            # Buscar si existe bloque 'skills' o añadirlo a 'persona'
            if "skills" in cortex.core_memory.blocks:
                cortex.core_memory.append("skills", update_str)
            else:
                cortex.core_memory.append("persona", f" Conoce las recetas: {summary_skills}.")
            core_updated = True

        result = IngestionResult(
            book_title=book_title,
            author=author,
            reader_npc=reader_name,
            tick_assimilated=current_tick,
            semantic_facts_count=len(semantic_facts),
            graph_edges_created=len(graph_edges),
            skills_acquired=[s.name for s in acquired_skills],
            archival_entry_id=doc_id,
            core_memory_updated=core_updated,
            summary=f"{reader_name} asimiló '{book_title}': {len(semantic_facts)} hechos ontológicos, "
                    f"{len(graph_edges)} conexiones en el grafo y {len(acquired_skills)} habilidades ejecutables."
        )

        return result

    @classmethod
    def _extract_semantic_triplets(cls, raw_text: str, book_title: str, author: str,
                                  category: str, current_tick: int,
                                  cortex: VanguardCognitiveCortex) -> Tuple[List[Dict[str, Any]], List[Tuple[str, str, str]]]:
        """
        Extrae hechos ontológicos y propiedades del texto y los ancla en:
        - BiTemporalMemoryStore (como hechos verificables)
        - Grafo de Entidades (como aristas tipadas)
        """
        facts = []
        edges = []

        # Reglas de extracción heurístico-semánticas para cocina, botica y artesanía
        lines = [l.strip() for l in raw_text.split("\n") if l.strip()]

        for line in lines:
            # Patrón 1: Propiedades o funciones ("X sirve para Y", "X requiere Y", "X tiene aroma Y")
            prop_match = re.search(r"([A-Za-záéíóúÁÉÍÓÚñÑ\s]+)\s+(sirve para|sirven para|requiere|requieren|aporta|aportan|posee el aroma|poseen el aroma|tiene un sabor|tienen un sabor|es incompatible con|se cosecha en)\s+([A-Za-záéíóúÁÉÍÓÚñÑ\s,]+)", line, re.IGNORECASE)
            if prop_match:
                subj = prop_match.group(1).strip().capitalize()
                pred = prop_match.group(2).strip().lower()
                obj = prop_match.group(3).strip()

                if len(subj) > 2 and len(obj) > 2:
                    # Registrar en BiTemporal
                    f_entry = cortex.bi_temporal.assert_fact(
                        subject=subj,
                        predicate=pred,
                        object_value=obj,
                        tick=current_tick,
                        source_type="literature",
                        source_agent=author,
                        confidence=0.95,
                        tags=[category, "propiedad", book_title.lower()]
                    )
                    facts.append({"subject": subj, "predicate": pred, "object": obj})

                    # Registrar en el Grafo de Entidades
                    rel_type = "REQUIRES" if "requiere" in pred else "PROVIDES" if "aporta" in pred else "RELATES_TO"
                    cortex.add_entity_relation(
                        source_entity=subj,
                        target_entity=obj,
                        relation_type=rel_type,
                        weight=0.90,
                        sentiment=0.3,
                        tick=current_tick,
                        notes=f"Extraído de '{book_title}'"
                    )
                    edges.append((subj, rel_type, obj))

            # Patrón 2: Armonías y maridajes ("La carne de X casa a la perfección con Y")
            pair_match = re.search(r"([A-Za-záéíóúÁÉÍÓÚñÑ\s]+)\s+(casa a la perfección con|combina con|aromatiza)\s+([A-Za-záéíóúÁÉÍÓÚñÑ\s,]+)", line, re.IGNORECASE)
            if pair_match:
                s_item = pair_match.group(1).strip().capitalize()
                t_item = pair_match.group(3).strip().capitalize()
                cortex.add_entity_relation(
                    source_entity=s_item,
                    target_entity=t_item,
                    relation_type="PAIRS_WELL_WITH",
                    weight=0.95,
                    sentiment=0.8,
                    tick=current_tick,
                    notes=f"Maridaje culinario según '{book_title}'"
                )
                edges.append((s_item, "PAIRS_WELL_WITH", t_item))

        # Registrar hechos agregados en items de memoria con modalidad FACT
        for f in facts:
            cortex.record_memory(
                modality="FACT",
                content=f"{f['subject']} {f['predicate']} {f['object']}.",
                tick=current_tick,
                importance=0.75,
                valence=0.1,
                confidence=0.95,
                provenance="literature",
                source_agent=author,
                entities=[f['subject'], f['object']],
                keywords=[f['subject'].lower(), f['object'].lower(), category.lower()],
                metadata=f
            )

        return facts, edges

    @classmethod
    def _extract_procedural_skills(cls, raw_text: str, book_title: str,
                                   category: str, current_tick: int,
                                   cortex: VanguardCognitiveCortex) -> List[ExecutableSkill]:
        """
        Detecta recetas y procesos operativos en el texto y los convierte
        en habilidades ejecutables deterministas registradas en cortex.skill_library.
        """
        acquired: List[ExecutableSkill] = []

        # Buscar bloques de recetas o fórmulas:
        # Formato esperado o detectado:
        # "Receta: [Nombre]" o "Elaboración de [Nombre]"
        # seguido de ingredientes, herramientas y pasos.
        recipe_blocks = re.split(r"(?:Receta|Elaboración|Fórmula|Instrucción):\s*", raw_text, flags=re.IGNORECASE)

        for block in recipe_blocks[1:]: # El primer bloque suele ser prólogo
            lines = [l.strip() for l in block.split("\n") if l.strip()]
            if not lines:
                continue

            # La primera línea es el título de la receta / habilidad
            recipe_name = lines[0].strip(" :-–#*")
            clean_id = f"skill_{re.sub(r'[^a-zA-Z0-9_]', '', recipe_name.lower().replace(' ', '_'))[:20]}"

            # Extraer herramientas necesarias
            req_tools = []
            req_materials: Dict[str, int] = {}
            steps: List[SkillStep] = []
            market_val = 3.0
            nutri_val = 30.0

            # Analizar el contenido del bloque
            full_block_text = " ".join(lines).lower()

            # Herramientas
            if "caldero" in full_block_text:
                req_tools.append("caldero_hierro")
            if "cuchillo" in full_block_text:
                req_tools.append("cuchillo_ancho")
            if "sarten" in full_block_text or "sartén" in full_block_text:
                req_tools.append("sarten_hierro")
            if "horno" in full_block_text or "artesa" in full_block_text:
                req_tools.append("horno_lena")
            if not req_tools:
                req_tools = ["utensilios_cocina"]

            # Ingredientes
            if "ciervo" in full_block_text or "venado" in full_block_text:
                req_materials["carne_ciervo"] = 1
                market_val += 1.5
                nutri_val += 20.0
            if "cordero" in full_block_text:
                req_materials["carne_cordero"] = 1
                market_val += 1.0
                nutri_val += 15.0
            if "enebro" in full_block_text:
                req_materials["bayas_enebro"] = 2
            if "cebolla" in full_block_text:
                req_materials["cebollas"] = 1
            if "vino" in full_block_text:
                req_materials["vino_sylvia"] = 1
            if "mantequilla" in full_block_text or "manteca" in full_block_text:
                req_materials["manteca"] = 1
            if not req_materials:
                req_materials["viandas_frescas"] = 1

            # Pasos cronológicos (buscar enumeraciones 1., 2., 3. o verbos imperativos)
            step_num = 1
            for l in lines[1:]:
                step_match = re.match(r"(?:Paso\s*)?(\d+)[\.\)]\s*(.*)", l, re.IGNORECASE)
                if step_match:
                    s_desc = step_match.group(2).strip()
                    # Clasificar verbo
                    action_word = "elaborar"
                    target_obj = "puesto_trabajo"
                    if "troce" in s_desc.lower() or "cort" in s_desc.lower() or "pic" in s_desc.lower():
                        action_word = "trocear"
                        target_obj = "tabla_corte"
                    elif "sofre" in s_desc.lower() or "dorar" in s_desc.lower():
                        action_word = "sofreir"
                        target_obj = req_tools[0] if req_tools else "caldero_hierro"
                    elif "herv" in s_desc.lower() or "coc" in s_desc.lower() or "fuego" in s_desc.lower():
                        action_word = "cocer_fuego_lento"
                        target_obj = "fogon_piedra"
                    elif "emplat" in s_desc.lower() or "serv" in s_desc.lower():
                        action_word = "emplatar"
                        target_obj = "cuenco_barro"

                    steps.append(SkillStep(
                        step_number=step_num,
                        action=action_word,
                        target=target_obj,
                        duration_ticks=10,
                        narrative_detail=s_desc
                    ))
                    step_num += 1

            # Si no se detectaron pasos enumerados, crear 3 pasos lógicos estándar
            if not steps:
                steps = [
                    SkillStep(1, "preparar_ingredientes", "tabla_roble", 5, f"Limpia y trocea los ingredientes para '{recipe_name}'."),
                    SkillStep(2, "cocinar_al_fogón", req_tools[0] if req_tools else "caldero_hierro", 20, f"Cocina a fuego uniforme hasta ligar los aromas de '{recipe_name}'."),
                    SkillStep(3, "emplatar_y_servir", "cuenco_barro", 5, f"Dispone el resultado de '{recipe_name}' humeante sobre vajilla limpia.")
                ]

            skill = ExecutableSkill(
                skill_id=clean_id,
                name=recipe_name,
                category=category,
                description=f"Elaboración tradicional de {recipe_name} según '{book_title}'.",
                source_origin=f"libro:{book_title}",
                required_tools=req_tools,
                required_materials=req_materials,
                required_station="cocina" if category == "cocina" else "taller",
                station_state_req="fuego_encendido",
                energy_cost=12.0,
                steps=steps,
                produced_item=clean_id.replace("skill_", "item_"),
                produced_item_name=recipe_name,
                nutritional_value=nutri_val,
                market_value_freebucks=market_val,
                comfort_bonus=0.35,
                mastery_level=0.30, # Nivel inicial de lectura
                times_practiced=0,
                notes=f"Adquirido mediante lectura atenta de '{book_title}'."
            )

            cortex.skill_library.register_skill(skill)
            acquired.append(skill)

            # Registrar también en el córtex como memoria de modalidad SKILL
            cortex.record_memory(
                modality="SKILL",
                content=f"Ha aprendido el protocolo para '{recipe_name}': {skill.description}",
                tick=current_tick,
                importance=0.88,
                valence=0.4,
                confidence=0.95,
                provenance="literature",
                source_agent=book_title,
                entities=[cortex.agent_name, recipe_name],
                keywords=[recipe_name.lower(), category.lower(), "habilidad", "receta"],
                metadata={"skill_id": clean_id, "category": category}
            )

        return acquired
