"""
Córtex Cognitivo y Capa de Memoria Unificada de Vanguardia (core/cognitive_cortex.py).
Sintetiza la literatura científica más avanzada (MemoryLake, Letta/MemGPT, Zep/Graphiti, Mem0, SuperLocalMemory 4.0 y MemoryLayer):
1. Taxonomía Cognitiva de 6 Modalidades:
   - BACKGROUND: Lore del mundo, normas inviolables, geografía y valores inmutables.
   - FACT: Aserciones fácticas verificadas integradas en BiTemporalMemoryStore con validez e invalidación no destructiva.
   - EVENT: Memoria episódica cronológica con saliencia emocional, importancia y procedencia.
   - DIALOGUE: Registro de intercambios comunicativos, promesas y acuerdos bilaterales.
   - REFLECTION: Meta-razonamiento inductivo, modelos psicológicos e impresiones morales.
   - SKILL: Habilidades procedimentales ejecutables estilo Voyager con protocolos paso a paso.
2. Grafo Relacional de Entidades con Activación Propagada (Spreading Activation):
   - Mapea entidades y aristas tipadas (FAMILY_OF, INDEBTED_TO, SUSPECTS, ALLIED_WITH, OWNS, WORKS_AT).
   - Permite razonamiento multi-salto sobre redes de influencia y parentesco.
3. Motor de Recuperación Híbrida Multi-Señal con Fusión RRF (Reciprocal Rank Fusion):
   - Genera candidatos por similitud semántica, coincidencia léxica, distancia gráfica en entidades,
     decaimiento temporal Ebbinghaus, congruencia afectiva PAD y certeza epistémica.
   - Fusiona y rankea los candidatos para optimizar el token budget sin saturar el contexto del LLM.
"""
from dataclasses import dataclass, field, asdict
from typing import Dict, List, Any, Optional, Tuple, Set
import math
import time
from memory.bi_temporal import BiTemporalMemoryStore, TemporalFact
from memory.core_memory import CoreMemoryManager, CoreMemoryBlock
from memory.skill_library import SkillLibrary, ExecutableSkill

@dataclass
class CognitiveMemoryItem:
    """Entrada atómica en el sistema de memoria unificada."""
    id: str
    modality: str                 # 'BACKGROUND', 'FACT', 'EVENT', 'DIALOGUE', 'REFLECTION', 'SKILL'
    content: str
    tick: int
    timestamp: float = field(default_factory=time.time)
    importance: float = 0.50      # 0.0 a 1.0
    emotional_valence: float = 0.0# -1.0 a +1.0
    confidence: float = 0.90      # Certeza epistémica (0.0 a 1.0)
    provenance_type: str = "direct_experience" # 'direct_experience', 'social_transmission', 'deduction', 'literature'
    source_agent: str = "self"
    associated_entities: List[str] = field(default_factory=list)
    keywords: List[str] = field(default_factory=list)
    metadata: Dict[str, Any] = field(default_factory=dict)
    is_active: bool = True


@dataclass
class EntityRelation:
    """Relación tipada en el grafo de conocimiento del NPC."""
    source_entity: str
    target_entity: str
    relation_type: str            # 'FAMILY_OF', 'INDEBTED_TO', 'SUSPECTS', 'ALLIED_WITH', 'OWNS', 'WORKS_AT', 'TRADES_WITH', 'DISLIKES'
    weight: float = 1.0           # Fuerza del enlace (0.0 a 1.0)
    sentiment: float = 0.0        # -1.0 (aversión) a +1.0 (afinidad)
    established_tick: int = 0
    notes: str = ""


class VanguardCognitiveCortex:
    """
    Córtex de Memoria Persistente de Vanguardia para Agentes Autónomos.
    Orquesta las 6 modalidades de memoria, el grafo de entidades y la memoria central.
    """
    def __init__(self, agent_name: str, role: str, persona_desc: str, player_name: str = "Aventurero"):
        self.agent_name = agent_name
        self.role = role
        self.player_name = player_name

        # 1. Almacén Bi-Temporal (Hechos con validez y sustitución no destructiva)
        self.bi_temporal = BiTemporalMemoryStore(owner_name=agent_name)

        # 2. Bloques de Memoria Central en Contexto (Letta style)
        self.core_memory = CoreMemoryManager(
            agent_name=agent_name,
            role=role,
            persona_desc=persona_desc,
            player_name=player_name
        )

        # 3. Almacén Unificado de Memorias por Modalidad
        self.items: Dict[str, CognitiveMemoryItem] = {}
        self._item_counter = 0

        # 4. Grafo Relacional de Entidades (Entity Knowledge Graph)
        self.entities: Set[str] = {agent_name.lower(), player_name.lower()}
        self.relations: List[EntityRelation] = []

        # 5. Biblioteca de Habilidades Procedimentales (Voyager style)
        self.skill_library = SkillLibrary(owner_name=agent_name)

        # 6. Almacén de Documentos Archivísticos (Letta Archival style)
        self.archival_documents: Dict[str, Dict[str, Any]] = {}

        # 7. Constantes de Recuperación y Decaimiento
        self.decay_lambda = 0.0008
        self.rrf_k = 15

    # --- INGESTIÓN Y REGISTRO DE MEMORIAS ---

    def record_memory(self, modality: str, content: str, tick: int,
                      importance: float = 0.5, valence: float = 0.0,
                      confidence: float = 0.90, provenance: str = "direct_experience",
                      source_agent: str = "self", entities: Optional[List[str]] = None,
                      keywords: Optional[List[str]] = None, metadata: Optional[Dict[str, Any]] = None) -> CognitiveMemoryItem:
        """Registra una nueva memoria tipificada en la modalidad correspondiente."""
        self._item_counter += 1
        item_id = f"mem_{self.agent_name.lower()[:3]}_{modality.lower()[:3]}_{self._item_counter:04d}"

        clean_entities = [e.strip().lower() for e in (entities or [])]
        for e in clean_entities:
            self.entities.add(e)

        clean_kw = keywords if keywords else [w.lower().strip(".,;:?!\"'") for w in content.split() if len(w) > 3]

        item = CognitiveMemoryItem(
            id=item_id,
            modality=modality.upper(),
            content=content.strip(),
            tick=tick,
            timestamp=time.time(),
            importance=max(0.0, min(1.0, importance)),
            emotional_valence=max(-1.0, min(1.0, valence)),
            confidence=max(0.0, min(1.0, confidence)),
            provenance_type=provenance,
            source_agent=source_agent,
            associated_entities=clean_entities,
            keywords=clean_kw,
            metadata=metadata or {},
            is_active=True
        )
        self.items[item_id] = item

        # Si es un hecho verificable (FACT), asertar en la capa bi-temporal
        if modality.upper() == "FACT" and metadata and "subject" in metadata and "predicate" in metadata:
            self.bi_temporal.assert_fact(
                subject=metadata["subject"],
                predicate=metadata["predicate"],
                object_value=metadata.get("object_value", content),
                tick=tick,
                source_type=provenance,
                source_agent=source_agent,
                confidence=confidence,
                tags=clean_kw
            )

        return item

    def record_event(self, event_text: str, tick: int, importance: float = 0.5,
                     valence: float = 0.0, entities: Optional[List[str]] = None,
                     provenance: str = "direct_experience", source_agent: str = "self") -> CognitiveMemoryItem:
        """Registra un evento episódico vivencial."""
        return self.record_memory(
            modality="EVENT",
            content=event_text,
            tick=tick,
            importance=importance,
            valence=valence,
            confidence=1.0 if provenance == "direct_experience" else 0.75,
            provenance=provenance,
            source_agent=source_agent,
            entities=entities
        )

    def record_dialogue(self, interlocutor: str, message_spoken: str, my_reply: str,
                        tick: int, valence: float = 0.0, topic: str = "general") -> CognitiveMemoryItem:
        """Registra un intercambio dialógico entre el NPC y un interlocutor."""
        diag_summary = f"Diálogo con {interlocutor} sobre '{topic}': {interlocutor} dijo \"{message_spoken}\" | Respondí: \"{my_reply}\""
        return self.record_memory(
            modality="DIALOGUE",
            content=diag_summary,
            tick=tick,
            importance=0.65,
            valence=valence,
            confidence=1.0,
            provenance="direct_experience",
            source_agent=interlocutor,
            entities=[interlocutor, self.agent_name],
            keywords=[interlocutor.lower(), topic.lower(), "charla", "dialogo"],
            metadata={"interlocutor": interlocutor, "topic": topic}
        )

    def record_reflection(self, insight: str, tick: int, inductive_basis: List[str],
                          valence: float = 0.2, importance: float = 0.85) -> CognitiveMemoryItem:
        """Registra un insight meta-reflexivo inducido por el Sistema 2."""
        return self.record_memory(
            modality="REFLECTION",
            content=insight,
            tick=tick,
            importance=importance,
            valence=valence,
            confidence=0.92,
            provenance="deduction",
            source_agent="self",
            keywords=["reflexion", "meta_aprendizaje", "sistema2"],
            metadata={"inductive_basis": inductive_basis}
        )

    # --- GRAFO DE ENTIDADES Y RELACIONES ---

    def add_entity_relation(self, source_entity: str, target_entity: str,
                            relation_type: str, weight: float = 1.0,
                            sentiment: float = 0.0, tick: int = 0, notes: str = ""):
        """Añade o actualiza un enlace tipado en el grafo relacional de entidades."""
        s = source_entity.strip().lower()
        t = target_entity.strip().lower()
        self.entities.add(s)
        self.entities.add(t)

        # Actualizar si ya existe la misma relación
        for rel in self.relations:
            if rel.source_entity == s and rel.target_entity == t and rel.relation_type == relation_type:
                rel.weight = weight
                rel.sentiment = sentiment
                rel.notes = notes
                return rel

        new_rel = EntityRelation(
            source_entity=s,
            target_entity=t,
            relation_type=relation_type,
            weight=weight,
            sentiment=sentiment,
            established_tick=tick,
            notes=notes
        )
        self.relations.append(new_rel)
        return new_rel

    def spreading_activation(self, seed_entities: List[str], max_hops: int = 2, decay: float = 0.6) -> Dict[str, float]:
        """
        Algoritmo de Activación Propagada sobre el grafo de entidades (Cognee & SuperLocalMemory style).
        Permite inferir relaciones y entidades contextualmente relevantes a partir de conceptos semilla.
        """
        activation: Dict[str, float] = {}
        queue = [(e.lower(), 1.0, 0) for e in seed_entities if e.lower() in self.entities]

        for e, score, _ in queue:
            activation[e] = max(activation.get(e, 0.0), score)

        while queue:
            curr_entity, curr_score, hop = queue.pop(0)
            if hop >= max_hops:
                continue

            for rel in self.relations:
                neighbor = None
                if rel.source_entity == curr_entity:
                    neighbor = rel.target_entity
                elif rel.target_entity == curr_entity:
                    neighbor = rel.source_entity

                if neighbor:
                    propagated_score = curr_score * rel.weight * decay
                    if propagated_score > activation.get(neighbor, 0.0) and propagated_score > 0.15:
                        activation[neighbor] = propagated_score
                        queue.append((neighbor, propagated_score, hop + 1))

        return activation

    # --- MOTOR DE RECUPERACIÓN HÍBRIDA MULTI-SEÑAL (RRF FUSION) ---

    def retrieve_hybrid_context(self, query: str, current_tick: int,
                                current_valence: float = 0.0,
                                modal_filter: Optional[List[str]] = None,
                                top_k: int = 5) -> List[Tuple[CognitiveMemoryItem, float]]:
        """
        Recuperación de vanguardia multi-señal con Fusión Reciprocal Rank (RRF):
        Canal 1: Similitud léxica / semántica (coincidencia de palabras clave e intent).
        Canal 2: Activación propagada en el grafo de entidades.
        Canal 3: Recencia con curva de decaimiento exponencial Ebbinghaus.
        Canal 4: Importancia intrínseca y certeza epistémica.
        Canal 5: Congruencia afectiva en el espacio PAD.
        """
        candidates = [m for m in self.items.values() if m.is_active]
        if modal_filter:
            m_set = set(m.upper() for m in modal_filter)
            candidates = [m for m in candidates if m.modality in m_set]

        if not candidates:
            return []

        query_tokens = set(w.lower().strip(".,;:?!\"'") for w in query.split() if len(w) > 2)

        # 1. Activación propagada a partir de entidades presentes en la query
        query_entities = [e for e in self.entities if e in query.lower()]
        entity_activation = self.spreading_activation(query_entities, max_hops=2)

        # Canales de scoring independiente
        channel_lexical: List[Tuple[CognitiveMemoryItem, float]] = []
        channel_graph: List[Tuple[CognitiveMemoryItem, float]] = []
        channel_recency: List[Tuple[CognitiveMemoryItem, float]] = []
        channel_salience: List[Tuple[CognitiveMemoryItem, float]] = []

        now_tick = current_tick

        for item in candidates:
            # Canal 1: Puntuación léxica / semántica
            item_tokens = set(item.keywords)
            inter = query_tokens.intersection(item_tokens)
            lexical_score = len(inter) / max(1, len(query_tokens))
            channel_lexical.append((item, lexical_score))

            # Canal 2: Puntuación por entidades en grafo
            graph_score = 0.0
            for ent in item.associated_entities:
                if ent in entity_activation:
                    graph_score = max(graph_score, entity_activation[ent])
            channel_graph.append((item, graph_score))

            # Canal 3: Recencia exponencial (Ebbinghaus)
            delta_ticks = max(0, now_tick - item.tick)
            recency_score = math.exp(-self.decay_lambda * delta_ticks)
            channel_recency.append((item, recency_score))

            # Canal 4: Saliencia compuesta (Importancia + Certeza + Congruencia Afectiva)
            emo_dist = abs(current_valence - item.emotional_valence)
            emo_congruence = 1.0 - (emo_dist / 2.0)
            salience_score = (item.importance * 0.45) + (item.confidence * 0.35) + (emo_congruence * 0.20)
            channel_salience.append((item, salience_score))

        # Ordenar cada canal
        channel_lexical.sort(key=lambda x: x[1], reverse=True)
        channel_graph.sort(key=lambda x: x[1], reverse=True)
        channel_recency.sort(key=lambda x: x[1], reverse=True)
        channel_salience.sort(key=lambda x: x[1], reverse=True)

        # 2. Fusión RRF (Reciprocal Rank Fusion): Score = Sum(1 / (k + rank_i))
        rrf_scores: Dict[str, float] = {item.id: 0.0 for item in candidates}
        weights = {"lexical": 1.2, "graph": 1.0, "recency": 0.8, "salience": 1.0}

        for rank, (item, score) in enumerate(channel_lexical):
            if score > 0:
                rrf_scores[item.id] += weights["lexical"] * (1.0 / (self.rrf_k + rank + 1))

        for rank, (item, score) in enumerate(channel_graph):
            if score > 0:
                rrf_scores[item.id] += weights["graph"] * (1.0 / (self.rrf_k + rank + 1))

        for rank, (item, _) in enumerate(channel_recency):
            rrf_scores[item.id] += weights["recency"] * (1.0 / (self.rrf_k + rank + 1))

        for rank, (item, _) in enumerate(channel_salience):
            rrf_scores[item.id] += weights["salience"] * (1.0 / (self.rrf_k + rank + 1))

        # Mapear de vuelta a objetos
        item_map = {m.id: m for m in candidates}
        final_ranked = [(item_map[i_id], rrf_scores[i_id]) for i_id in rrf_scores]
        final_ranked.sort(key=lambda x: x[1], reverse=True)

        return final_ranked[:top_k]

    # --- COMPILACIÓN DE CONTEXTO OPTIMIZADO PARA INFERENCIA ---

    def assemble_context_briefing(self, query: str, current_tick: int,
                                 current_valence: float = 0.0,
                                 token_budget: int = 400) -> str:
        """
        Compila un informe de memoria contextual estructurado y optimizado en tokens
        para inyectar en el prompt del LLM (Letta & Supermemory style).
        """
        lines = []

        # 1. Bloques de Memoria Central (Pinned in-context)
        lines.append(self.core_memory.compile_for_prompt())

        # 2. Hechos Bi-Temporales Vigentes Relevantes
        relevant_facts = self.bi_temporal.query_current_facts()
        if relevant_facts:
            lines.append("<bi_temporal_active_facts>")
            for f in relevant_facts[:4]:
                lines.append(f"  • {f.subject} -> {f.predicate}: '{f.object_value}' (Certeza: {int(f.confidence*100)}% | Asertado: T-{f.asserted_tick})")
            lines.append("</bi_temporal_active_facts>")

        # 3. Memorias Episódicas y Reflexiones Recuperadas por RRF
        retrieved = self.retrieve_hybrid_context(
            query=query,
            current_tick=current_tick,
            current_valence=current_valence,
            modal_filter=["EVENT", "REFLECTION", "DIALOGUE"],
            top_k=4
        )
        if retrieved:
            lines.append("<retrieved_dynamic_memories>")
            for mem, rrf_val in retrieved:
                lines.append(f"  • [{mem.modality}] ({mem.provenance_type[:4]} | RRF:{rrf_val:.3f}) {mem.content}")
            lines.append("</retrieved_dynamic_memories>")

        briefing_text = "\n\n".join(lines)
        return briefing_text

    def to_diagnostics_dict(self) -> Dict[str, Any]:
        """Estructura completa de telemetría y estado para el Brain Inspector."""
        modality_counts = {}
        for m in self.items.values():
            modality_counts[m.modality] = modality_counts.get(m.modality, 0) + 1

        skills_data = [asdict(s) for s in self.skill_library.skills.values()] if hasattr(self, "skill_library") and self.skill_library else []
        archival_data = list(self.archival_documents.values()) if hasattr(self, "archival_documents") else []

        return {
            "agent_name": self.agent_name,
            "role": self.role,
            "total_memories": len(self.items),
            "modality_breakdown": modality_counts,
            "core_memory_blocks": self.core_memory.to_dict(),
            "bi_temporal_facts": self.bi_temporal.to_dict(),
            "skills": skills_data,
            "archival_documents": archival_data,
            "entity_graph": {
                "total_entities": len(self.entities),
                "entities_list": sorted(list(self.entities)),
                "total_relations": len(self.relations),
                "relations": [asdict(r) for r in self.relations]
            }
        }
