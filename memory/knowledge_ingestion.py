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
                                current_tick: int = 0,
                                llm_client: Optional[Any] = None) -> IngestionResult:
        """
        Lee y asimila un documento completo en el Córtex Cognitivo del NPC.
        Si se provee un llm_client online, realiza extracción estructurada agnóstica de dominio;
        en caso contrario aplica extracción heurística multi-dominio (cocina, forja, alquimia, panadería, botánica, leyes).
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
            metadata={"book_id": doc_id, "category": category},
            lazy_embed=True,
        )

        # 4. EXTRACCIÓN SEMÁNTICA (LLM estructurado si está online + heurística multi-dominio)
        llm_extracted = None
        if llm_client and hasattr(llm_client, "request_structured_json"):
            prompt = (
                f"Extrae conocimiento estructurado del tratado '{book_title}' ({category}) de {author}.\n"
                f"Texto:\n{raw_text[:2500]}\n\n"
                "Responde SOLO JSON con:\n"
                "{\"facts\": [{\"subject\": \"...\", \"predicate\": \"...\", \"object_value\": \"...\"}], "
                "\"skills\": [{\"name\": \"...\", \"station\": \"...\", \"tools\": [], \"materials\": {}, \"steps\": []}]}"
            )
            from core.llm_client import call_structured_json
            llm_extracted = call_structured_json(llm_client, prompt, max_tokens=500, task_type="book_ingestion")

        semantic_facts, graph_edges = cls._extract_semantic_triplets(
            raw_text=raw_text,
            book_title=book_title,
            author=author,
            category=category,
            current_tick=current_tick,
            cortex=cortex,
            llm_facts=(llm_extracted.get("facts") if isinstance(llm_extracted, dict) else None),
        )

        # 5. EXTRACCIÓN PROCEDIMENTAL (Habilidades ejecutables multi-dominio estilo Voyager)
        acquired_skills = cls._extract_procedural_skills(
            raw_text=raw_text,
            book_title=book_title,
            category=category,
            current_tick=current_tick,
            cortex=cortex,
            llm_skills=(llm_extracted.get("skills") if isinstance(llm_extracted, dict) else None),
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
                                  cortex: VanguardCognitiveCortex,
                                  llm_facts: Optional[List[Dict[str, Any]]] = None) -> Tuple[List[Dict[str, Any]], List[Tuple[str, str, str]]]:
        """
        Extrae hechos ontológicos y propiedades del texto y los ancla en:
        - BiTemporalMemoryStore (como hechos verificables sin doble aserción)
        - Grafo de Entidades (como aristas tipadas)
        """
        facts = []
        edges = []

        # Incorporar tripletas extraídas por LLM si están disponibles
        if isinstance(llm_facts, list):
            for lf in llm_facts:
                if not isinstance(lf, dict):
                    continue
                subj = str(lf.get("subject", "")).strip()
                pred = str(lf.get("predicate", "")).strip().lower()
                obj = str(lf.get("object_value", lf.get("object", ""))).strip()
                if len(subj) > 2 and pred and len(obj) > 2:
                    facts.append({"subject": subj, "predicate": pred, "object_value": obj, "object": obj})
                    rel_type = "REQUIRES" if "requier" in pred else "PROVIDES" if "aport" in pred else "RELATES_TO"
                    cortex.add_entity_relation(
                        source_entity=subj, target_entity=obj, relation_type=rel_type,
                        weight=0.90, sentiment=0.3, tick=current_tick, notes=f"Extraído por LLM de '{book_title}'"
                    )
                    edges.append((subj, rel_type, obj))

        # Reglas de extracción heurístico-semánticas multi-dominio
        lines = [l.strip() for l in raw_text.split("\n") if l.strip()]

        for line in lines:
            prop_match = re.search(
                r"([A-Za-záéíóúÁÉÍÓÚñÑ\s]+)\s+"
                r"(sirve para|sirven para|requiere|requieren|aporta|aportan|posee el aroma|poseen el aroma|"
                r"tiene un sabor|tienen un sabor|es incompatible con|se cosecha en|se funde a|cura|prohíbe|prohibe|exige|permite)\s+"
                r"([A-Za-záéíóúÁÉÍÓÚñÑ0-9\s,%]+)",
                line, re.IGNORECASE
            )
            if prop_match:
                subj = prop_match.group(1).strip().capitalize()
                pred = prop_match.group(2).strip().lower()
                obj = prop_match.group(3).strip().rstrip(".")
                if len(subj) > 2 and len(obj) > 2 and not any(
                    f["subject"].lower() == subj.lower() and f["predicate"] == pred for f in facts
                ):
                    facts.append({"subject": subj, "predicate": pred, "object_value": obj, "object": obj})
                    rel_type = "REQUIRES" if ("requier" in pred or "exige" in pred) else ("PROVIDES" if ("aport" in pred or "cura" in pred) else "RELATES_TO")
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

        # Registrar cada hecho una única vez (record_memory aserta automáticamente en BiTemporalMemoryStore)
        for f in facts:
            cortex.record_memory(
                modality="FACT",
                content=f"{f['subject']} {f['predicate']} {f['object_value']}.",
                tick=current_tick,
                importance=0.75,
                valence=0.1,
                confidence=0.95,
                provenance="literature",
                source_agent=author,
                entities=[f['subject'], f['object_value']],
                keywords=[f['subject'].lower(), f['object_value'].lower(), category.lower(), "propiedad", book_title.lower()],
                metadata=f,
                lazy_embed=True,
            )

        return facts, edges

    @classmethod
    def _extract_procedural_skills(cls, raw_text: str, book_title: str,
                                   category: str, current_tick: int,
                                   cortex: VanguardCognitiveCortex,
                                   llm_skills: Optional[List[Dict[str, Any]]] = None) -> List[ExecutableSkill]:
        """
        Detecta recetas, fórmulas y procesos operativos multi-dominio (cocina, forja, alquimia,
        panadería, carpintería, herboristería) y los registra en cortex.skill_library.
        """
        acquired: List[ExecutableSkill] = []
        cat_low = category.lower()

        # 0. Habilidades extraídas directamente por LLM si existen
        if isinstance(llm_skills, list):
            for lsk in llm_skills:
                if not isinstance(lsk, dict) or not lsk.get("name"):
                    continue
                r_name = str(lsk["name"]).strip()
                clean_id = f"skill_{re.sub(r'[^a-zA-Z0-9_]', '', r_name.lower().replace(' ', '_'))[:24]}"
                steps_list = [
                    SkillStep(i + 1, "ejecutar", str(lsk.get("station", "taller")), 8, str(st))
                    for i, st in enumerate(lsk.get("steps", []) or [f"Ejecutar técnica de {r_name}"])
                ]
                raw_tools = lsk.get("tools") or []
                if isinstance(raw_tools, str):
                    req_tools_llm = [raw_tools.strip()] if raw_tools.strip() else []
                elif isinstance(raw_tools, list):
                    req_tools_llm = [str(t).strip() for t in raw_tools if str(t).strip()]
                else:
                    req_tools_llm = []

                raw_mats = lsk.get("materials")
                req_mats_llm: Dict[str, int] = {}
                if isinstance(raw_mats, dict):
                    for k, v in raw_mats.items():
                        try:
                            qty = int(float(v)) if isinstance(v, (int, float, str)) else (len(v) if isinstance(v, list) else 1)
                        except (ValueError, TypeError):
                            qty = 1
                        req_mats_llm[str(k).strip()] = max(1, qty)
                elif isinstance(raw_mats, list):
                    for m_item in raw_mats:
                        if isinstance(m_item, dict) and m_item.get("name"):
                            req_mats_llm[str(m_item["name"]).strip()] = 1
                        elif str(m_item).strip():
                            req_mats_llm[str(m_item).strip()] = 1

                skill = ExecutableSkill(
                    skill_id=clean_id,
                    name=r_name,
                    category=cat_low,
                    description=f"Procedimiento de {r_name} extraído de '{book_title}'.",
                    source_origin=f"libro:{book_title}",
                    required_tools=req_tools_llm,
                    required_materials=req_mats_llm,
                    required_station=str(lsk.get("station", cat_low or "taller")),
                    station_state_req="libre",
                    steps=steps_list,
                    produced_item=clean_id.replace("skill_", "item_"),
                    produced_item_name=r_name,
                    market_value_silver=4.0,
                    mastery_level=0.30,
                )
                cortex.skill_library.register_skill(skill)
                acquired.append(skill)

        # Buscar bloques de recetas, fórmulas o protocolos:
        recipe_blocks = re.split(r"(?:Receta|Elaboración|Fórmula|Protocolo|Forja|Instrucción):\s*", raw_text, flags=re.IGNORECASE)

        TOOL_LEXICON = {
            "caldero": "caldero_hierro",
            "cuchillo": "cuchillo_ancho",
            "sarten": "sarten_hierro",
            "sartén": "sarten_hierro",
            "horno": "horno_lena",
            "artesa": "artesa",
            "yunque": "yunque",
            "martillo": "martillo_forja",
            "fuelle": "fuelle",
            "tenazas": "tenazas",
            "alambique": "alambique_cobre",
            "frasco": "frascos_vidrio",
            "mortero": "mortero",
            "sierra": "herramientas_taller",
            "cincel": "herramientas_taller",
        }
        MATERIAL_LEXICON = {
            "ciervo": ("carne_ciervo", 1, 1.5, 20.0),
            "venado": ("carne_ciervo", 1, 1.5, 20.0),
            "cordero": ("carne_cordero", 1, 1.0, 15.0),
            "enebro": ("bayas_enebro", 2, 0.5, 5.0),
            "cebolla": ("cebollas", 1, 0.2, 5.0),
            "vino": ("vino_sylvia", 1, 0.8, 5.0),
            "mantequilla": ("manteca", 1, 0.4, 8.0),
            "manteca": ("manteca", 1, 0.4, 8.0),
            "harina": ("harina", 1, 0.5, 15.0),
            "lirio": ("lirios_lago", 2, 1.5, 10.0),
            "miel": ("miel_brezo", 1, 0.8, 10.0),
            "manantial": ("agua_manantial", 2, 0.2, 5.0),
            "hierro": ("lingote_hierro", 1, 3.0, 0.0),
            "acero": ("lingote_acero", 1, 4.5, 0.0),
            "roble": ("madera_roble", 2, 1.0, 0.0),
            "carbón": ("carbon_fragua", 2, 0.8, 0.0),
            "carbon": ("carbon_fragua", 2, 0.8, 0.0),
        }
        DEFAULT_STATION_BY_CAT = {
            "cocina": "cocina",
            "panaderia": "tahona",
            "forja": "forja",
            "herreria": "forja",
            "alquimia": "alquimia",
            "herboristeria": "alquimia",
            "carpinteria": "taller",
        }

        for block in recipe_blocks[1:]:
            lines = [l.strip() for l in block.split("\n") if l.strip()]
            if not lines:
                continue

            recipe_name = lines[0].strip(" :-–#*")
            clean_id = f"skill_{re.sub(r'[^a-zA-Z0-9_]', '', recipe_name.lower().replace(' ', '_'))[:24]}"
            if any(s.skill_id == clean_id for s in acquired):
                continue

            req_tools = []
            req_materials: Dict[str, int] = {}
            steps: List[SkillStep] = []
            market_val = 3.0
            nutri_val = 30.0 if cat_low in ("cocina", "panaderia") else 0.0

            full_block_text = " ".join(lines).lower()

            for kw, tool_id in TOOL_LEXICON.items():
                if kw in full_block_text and tool_id not in req_tools:
                    req_tools.append(tool_id)
            if not req_tools:
                req_tools = ["utensilios_cocina"] if cat_low == "cocina" else ["herramientas_taller"]

            for kw, (mat_id, qty, m_add, n_add) in MATERIAL_LEXICON.items():
                # Evitar confundir el material de un utensilio ('caldero de hierro', 'sartén de hierro') con un ingrediente culinario
                if kw in ("hierro", "acero") and cat_low in ("cocina", "panaderia", "alquimia", "herboristeria"):
                    if f"lingote de {kw}" not in full_block_text and f"mena de {kw}" not in full_block_text:
                        continue
                if kw in full_block_text and mat_id not in req_materials:
                    req_materials[mat_id] = qty
                    market_val += m_add
                    nutri_val += n_add
            if not req_materials:
                req_materials["viandas_frescas" if cat_low == "cocina" else "materias_primas"] = 1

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
                required_station=DEFAULT_STATION_BY_CAT.get(cat_low, "taller"),
                station_state_req="fuego_encendido" if cat_low in ("cocina", "panaderia", "forja", "herreria") else "libre",
                energy_cost=12.0,
                steps=steps,
                produced_item=clean_id.replace("skill_", "item_"),
                produced_item_name=recipe_name,
                nutritional_value=nutri_val,
                market_value_silver=market_val,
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
                metadata={"skill_id": clean_id, "category": category},
                lazy_embed=True,
            )

        return acquired
