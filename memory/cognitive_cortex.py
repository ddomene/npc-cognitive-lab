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
import hashlib
import math
import time
import numpy as np
from memory.bi_temporal import BiTemporalMemoryStore, TemporalFact
from memory.core_memory import CoreMemoryManager, CoreMemoryBlock
from memory.skill_library import SkillLibrary, ExecutableSkill
from memory.embeddings import (
    BM25Scorer, HybridEmbeddingEngine, get_shared_embedding_engine,
    normalize_spanish, tokenize_spanish_tuple,
)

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
    embedding: Optional[List[float]] = field(default=None, repr=False)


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

        # 7. Motor de Embeddings Híbrido (Vector Coseno + Okapi BM25) y Constantes RRF
        self.embedding_engine: HybridEmbeddingEngine = get_shared_embedding_engine(enable_remote=False)
        self.bm25 = BM25Scorer(k1=1.5, b=0.75)
        self._bm25_tokens_cache: Dict[str, Tuple[str, ...]] = {}
        self._last_sleep_tick: int = -1
        self._exp_success_counts: Dict[str, int] = {}
        self._last_reflexion_by_domain: Dict[str, Tuple[int, str]] = {}
        self.decay_lambda = 0.0008
        self.rrf_k = 15

    # --- INGESTIÓN Y REGISTRO DE MEMORIAS ---

    def record_memory(self, modality: str, content: str, tick: int,
                      importance: float = 0.5, valence: float = 0.0,
                      confidence: float = 0.90, provenance: str = "direct_experience",
                      source_agent: str = "self", entities: Optional[List[str]] = None,
                      keywords: Optional[List[str]] = None, metadata: Optional[Dict[str, Any]] = None,
                      lazy_embed: bool = False) -> CognitiveMemoryItem:
        """Registra una nueva memoria tipificada en la modalidad correspondiente."""
        self._item_counter += 1
        owner_hash = hashlib.md5(self.agent_name.lower().encode("utf-8")).hexdigest()[:6]
        item_id = f"mem_{owner_hash}_{modality.lower()[:3]}_{self._item_counter:04d}"

        clean_entities = [e.strip().lower() for e in (entities or [])]
        for e in clean_entities:
            self.entities.add(e)

        clean_kw = keywords if keywords else [w.lower().strip(".,;:?!\"'") for w in content.split() if len(w) > 3]
        mod_up = modality.upper()
        # Lazy embedding (Fase 4.5): eventos rutinarios (<0.65) o con lazy_embed=True
        # se guardan en O(1) en el diario y se embeben en lote bajo demanda al ejecutar RRF;
        # hitos salientes (>=0.65), hechos, reflexiones, habilidades y diálogos directos se embeben de inmediato para A-MEM.
        should_embed_eager = (not lazy_embed) and ((mod_up in ("FACT", "REFLECTION", "SKILL", "DIALOGUE")) or (importance >= 0.65))
        emb_vec = None
        if should_embed_eager:
            embed_input = f"{content.strip()} {' '.join(clean_entities)} {' '.join(clean_kw)}".strip()
            emb_vec = self.embedding_engine.embed(embed_input)

        item = CognitiveMemoryItem(
            id=item_id,
            modality=mod_up,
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
            is_active=True,
            embedding=emb_vec.tolist() if emb_vec is not None else None
        )
        self.items[item_id] = item

        # A-MEM (arXiv:2502.12110): Enlazado asociativo retrospectivo vectorizado tipo Zettelkasten
        if emb_vec is not None and mod_up in ("EVENT", "DIALOGUE", "REFLECTION", "FACT", "SKILL") and len(self.items) > 1:
            self._link_memory_amem(item, emb_vec)

        # Si es un hecho verificable (FACT), asertar en la capa bi-temporal
        if mod_up == "FACT" and metadata and "subject" in metadata and "predicate" in metadata:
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

    def _link_memory_amem(self, new_item: CognitiveMemoryItem, new_vec: Optional[np.ndarray],
                          max_links: int = 2, min_sim: float = 0.42):
        """
        Enlazado bidireccional retrospectivo estilo A-MEM (Zettelkasten) vectorizado en NumPy:
        compara contra los últimos 36 recuerdos ya embebidos (evita inferencias ONNX en cascada).
        """
        if new_vec is None or len(new_vec) == 0:
            return
        dim = int(new_vec.shape[0])
        self_name_low = self.agent_name.lower()
        new_ents = {e for e in new_item.associated_entities if e and e != self_name_low}

        recent_pool = [
            m for m in list(self.items.values())[-48:]
            if m.is_active and m.id != new_item.id and m.modality != "BACKGROUND"
            and m.embedding is not None and len(m.embedding) == dim
        ][-36:]
        if not recent_pool:
            return

        mat = np.asarray([m.embedding for m in recent_pool], dtype=np.float32)
        sims = mat @ new_vec.astype(np.float32)

        scored: List[Tuple[float, CognitiveMemoryItem]] = []
        for idx, other in enumerate(recent_pool):
            sim = float(sims[idx])
            other_ents = {e for e in other.associated_entities if e and e != self_name_low}
            ent_overlap = len(new_ents & other_ents)
            combined = sim + (0.12 * min(2, ent_overlap))
            if combined >= min_sim:
                scored.append((combined, other))

        if not scored:
            return
        scored.sort(key=lambda x: x[0], reverse=True)
        new_links = list(new_item.metadata.get("linked_memory_ids", []))
        for _, target in scored[:max_links]:
            if target.id not in new_links:
                new_links.append(target.id)
            t_links = list(target.metadata.get("linked_memory_ids", []))
            if new_item.id not in t_links:
                t_links.append(new_item.id)
                target.metadata["linked_memory_ids"] = t_links[-6:]
            # Evolución retrospectiva de etiquetas contextuales
            shared_tags = sorted((set(new_item.keywords) & set(target.keywords)) | (new_ents & set(target.associated_entities)))
            if shared_tags:
                existing_tags = set(target.metadata.get("amem_context_tags", []))
                existing_tags.update(shared_tags[:3])
                target.metadata["amem_context_tags"] = sorted(existing_tags)[:8]
        new_item.metadata["linked_memory_ids"] = new_links[:6]

    def get_daily_diary(self, current_tick: int, window_ticks: int = 96) -> List[Dict[str, Any]]:
        """Devuelve la crónica episódica ordenada de todo lo vivido por el NPC en las últimas 24h."""
        min_tick = max(0, current_tick - window_ticks)
        entries = [
            m for m in self.items.values()
            if m.is_active and m.tick >= min_tick and m.modality in ("EVENT", "DIALOGUE", "REFLECTION", "SKILL")
        ]
        entries.sort(key=lambda m: (m.tick, m.timestamp))
        return [
            {
                "id": m.id,
                "tick": m.tick,
                "modality": m.modality,
                "content": m.content,
                "valence": m.emotional_valence,
                "importance": m.importance,
                "linked_memory_ids": m.metadata.get("linked_memory_ids", []),
            }
            for m in entries
        ]

    def record_event(self, event_text: str, tick: int, importance: float = 0.5,
                     valence: float = 0.0, entities: Optional[List[str]] = None,
                     provenance: str = "direct_experience", source_agent: str = "self",
                     metadata: Optional[Dict[str, Any]] = None,
                     lazy_embed: bool = False) -> CognitiveMemoryItem:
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
            entities=entities,
            metadata=metadata,
            lazy_embed=lazy_embed,
        )

    def record_dialogue(self, interlocutor: str, message_spoken: str, my_reply: str,
                        tick: int, valence: float = 0.0, topic: str = "general",
                        lazy_embed: bool = False) -> CognitiveMemoryItem:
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
            metadata={"interlocutor": interlocutor, "topic": topic},
            lazy_embed=lazy_embed,
        )

    def record_reflection(self, insight: str, tick: int, inductive_basis: List[str],
                          valence: float = 0.2, importance: float = 0.85,
                          lazy_embed: bool = False) -> CognitiveMemoryItem:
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
            metadata={"inductive_basis": inductive_basis},
            lazy_embed=lazy_embed,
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
        if len(self.relations) > 250:
            # Preservar relaciones de mayor peso/recencia para evitar crecimiento infinito en simulaciones largas
            self.relations.sort(key=lambda r: (r.weight, r.established_tick), reverse=True)
            self.relations = self.relations[:250]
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

    # --- MOTOR DE RECUPERACIÓN HÍBRIDA MULTI-SEÑAL DE 5 CANALES (RRF FUSION) ---

    def _ensure_item_embedding(self, item: CognitiveMemoryItem) -> np.ndarray:
        if item.embedding is not None and len(item.embedding) == self.embedding_engine.dim:
            return np.asarray(item.embedding, dtype=np.float32)
        embed_input = f"{item.content} {' '.join(item.associated_entities)} {' '.join(item.keywords)}".strip()
        vec = self.embedding_engine.embed(embed_input)
        item.embedding = vec.tolist()
        return vec

    def retrieve_hybrid_detailed(self, query: str, current_tick: int,
                                 current_valence: float = 0.0,
                                 modal_filter: Optional[List[str]] = None,
                                 top_k: int = 5,
                                 ablation_flags: Optional[Dict[str, bool]] = None,
                                 embed_missing_lazy: bool = True) -> List[Dict[str, Any]]:
        """
        Recuperación híbrida de 5 canales con Fusión Reciprocal Rank (RRF) y desglose por canal:
          Canal 1: Similitud Semántica Vectorial (Coseno sobre embeddings neurales 384d+ / híbridos).
          Canal 2: Okapi BM25 en español (con normalización de acentos y stemming).
          Canal 3: Activación Propagada en el Grafo de Entidades (Spreading Activation).
          Canal 4: Recencia con curva exponencial Ebbinghaus (modulada por relevancia semántica).
          Canal 5: Saliencia compuesta (Importancia + Certeza Epistémica + Congruencia PAD).
        Admite ablation_flags opcionales para estudios de ablación ceteris paribus.
        """
        flags = ablation_flags or {}
        use_vector = flags.get("use_vector", True)
        use_bm25 = flags.get("use_bm25", True)
        use_graph = flags.get("use_graph", True)
        use_amem = flags.get("use_amem", True)

        candidates = [m for m in self.items.values() if m.is_active]
        if modal_filter:
            m_set = set(m.upper() for m in modal_filter)
            candidates = [m for m in candidates if m.modality in m_set]

        if not candidates:
            return []

        # Canal 1: Vector coseno (con batch embedding lazy para recuerdos sin vector vigente)
        q_vec = self.embedding_engine.embed(query) if use_vector else None
        if use_vector and embed_missing_lazy:
            target_dim = int(q_vec.shape[0]) if q_vec is not None else self.embedding_engine.dim
            need_embed_items = [m for m in candidates if m.embedding is None or len(m.embedding) != target_dim]
            if need_embed_items:
                batch_texts = [f"{m.content} {' '.join(m.associated_entities)} {' '.join(m.keywords)}".strip() for m in need_embed_items]
                batch_vecs = self.embedding_engine.embed_batch(batch_texts)
                for m, bv in zip(need_embed_items, batch_vecs):
                    m.embedding = bv.tolist()

        # Canal 2: BM25 pre-tokenizado y cacheado por item.id (evita O(N^2) en horizontes de meses)
        if use_bm25:
            tok_docs: List[Tuple[str, ...]] = []
            cache = self._bm25_tokens_cache
            for m in candidates:
                toks = cache.get(m.id)
                if toks is None:
                    raw_txt = f"{m.content} {' '.join(m.associated_entities)} {' '.join(m.keywords)}"
                    toks = tokenize_spanish_tuple(raw_txt, stem=True)
                    cache[m.id] = toks
                tok_docs.append(toks)
            bm25_scores = self.bm25.score_pretokenized(query, tok_docs)
        else:
            bm25_scores = [0.0] * len(candidates)

        # Canal 3: Spreading activation en el grafo de entidades
        entity_activation: Dict[str, float] = {}
        if use_graph:
            q_norm = normalize_spanish(query)
            query_entities = [e for e in self.entities if normalize_spanish(e) in q_norm]
            entity_activation = self.spreading_activation(query_entities, max_hops=2)

        channel_vector: List[Tuple[CognitiveMemoryItem, float]] = []
        channel_bm25: List[Tuple[CognitiveMemoryItem, float]] = []
        channel_graph: List[Tuple[CognitiveMemoryItem, float]] = []
        channel_recency: List[Tuple[CognitiveMemoryItem, float]] = []
        channel_salience: List[Tuple[CognitiveMemoryItem, float]] = []
        raw_signals: Dict[str, Dict[str, float]] = {}

        for idx, item in enumerate(candidates):
            if use_vector and q_vec is not None and item.embedding is not None:
                item_vec = np.asarray(item.embedding, dtype=np.float32)
                vec_sim = max(0.0, self.embedding_engine.cosine_similarity(q_vec, item_vec))
            else:
                vec_sim = 0.0
            bm25_s = float(bm25_scores[idx])

            graph_s = 0.0
            if use_graph:
                for ent in item.associated_entities:
                    if ent in entity_activation:
                        graph_s = max(graph_s, entity_activation[ent])

            delta_ticks = max(0, current_tick - item.tick)
            recency_s = math.exp(-self.decay_lambda * delta_ticks)

            emo_dist = abs(current_valence - item.emotional_valence)
            emo_congruence = 1.0 - (emo_dist / 2.0)
            salience_s = (item.importance * 0.45) + (item.confidence * 0.35) + (emo_congruence * 0.20)

            channel_vector.append((item, vec_sim))
            channel_bm25.append((item, bm25_s))
            channel_graph.append((item, graph_s))
            channel_recency.append((item, recency_s))
            channel_salience.append((item, salience_s))
            raw_signals[item.id] = {
                "vector_cosine": round(vec_sim, 4),
                "bm25": round(bm25_s, 4),
                "entity_graph": round(graph_s, 4),
                "recency": round(recency_s, 4),
                "salience_pad": round(salience_s, 4),
            }

        channel_vector.sort(key=lambda x: x[1], reverse=True)
        channel_bm25.sort(key=lambda x: x[1], reverse=True)
        channel_graph.sort(key=lambda x: x[1], reverse=True)
        channel_recency.sort(key=lambda x: x[1], reverse=True)
        channel_salience.sort(key=lambda x: x[1], reverse=True)

        rrf_scores: Dict[str, float] = {item.id: 0.0 for item in candidates}
        rrf_k = min(self.rrf_k, 25)
        weights = {"vector": 2.2, "bm25": 1.4, "graph": 1.15, "recency": 0.28, "salience": 0.38}

        for rank, (item, score) in enumerate(channel_vector):
            if score > 0.04:
                rrf_scores[item.id] += weights["vector"] * (1.0 / (rrf_k + rank + 1))
                rrf_scores[item.id] += 0.16 * score

        for rank, (item, score) in enumerate(channel_bm25):
            if score > 0.0:
                rrf_scores[item.id] += weights["bm25"] * (1.0 / (rrf_k + rank + 1))

        for rank, (item, score) in enumerate(channel_graph):
            if score > 0.0:
                rrf_scores[item.id] += weights["graph"] * (1.0 / (rrf_k + rank + 1))

        # Modular recencia y saliencia por señal semántica para que distractores recientes irrelevantes no desplacen recuerdos clave
        for rank, (item, _) in enumerate(channel_recency):
            sig = raw_signals[item.id]
            rel_gate = 1.0 if (sig["vector_cosine"] >= 0.22 or sig["bm25"] > 0.0 or sig["entity_graph"] > 0.0) else 0.25
            rrf_scores[item.id] += (weights["recency"] * rel_gate) * (1.0 / (rrf_k + rank + 1))

        for rank, (item, _) in enumerate(channel_salience):
            sig = raw_signals[item.id]
            rel_gate = 1.0 if (sig["vector_cosine"] >= 0.22 or sig["bm25"] > 0.0 or sig["entity_graph"] > 0.0) else 0.25
            rrf_scores[item.id] += (weights["salience"] * rel_gate) * (1.0 / (rrf_k + rank + 1))

        item_map = {m.id: m for m in candidates}

        # Propagación asociativa A-MEM multi-salto sobre recuerdos enlazados retrospectivamente
        if use_amem:
            top_seeds = sorted(rrf_scores.keys(), key=lambda i: rrf_scores[i], reverse=True)[:3]
            for sid in top_seeds:
                seed_score = rrf_scores[sid]
                if seed_score <= 0.04:
                    continue
                for linked_id in item_map[sid].metadata.get("linked_memory_ids", []):
                    if linked_id in rrf_scores and linked_id != sid:
                        rrf_scores[linked_id] += 0.14 * seed_score

        ordered_ids = sorted(rrf_scores.keys(), key=lambda i: rrf_scores[i], reverse=True)[:top_k]

        return [
            {
                "item": item_map[i_id],
                "rrf_score": round(rrf_scores[i_id], 5),
                "channels": raw_signals[i_id],
                "linked_memory_ids": item_map[i_id].metadata.get("linked_memory_ids", []),
                "embedding_backend": self.embedding_engine.active_backend,
            }
            for i_id in ordered_ids
        ]

    def retrieve_hybrid_context(self, query: str, current_tick: int,
                                current_valence: float = 0.0,
                                modal_filter: Optional[List[str]] = None,
                                top_k: int = 5) -> List[Tuple[CognitiveMemoryItem, float]]:
        """Recuperación híbrida 5-canales compatible hacia atrás devolviendo [(CognitiveMemoryItem, rrf_score)]."""
        detailed = self.retrieve_hybrid_detailed(
            query=query,
            current_tick=current_tick,
            current_valence=current_valence,
            modal_filter=modal_filter,
            top_k=top_k,
        )
        return [(entry["item"], entry["rrf_score"]) for entry in detailed]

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

        # 2.5. Habilidades procedimentales distinguiendo oficio propio vs. aprendidas de otro maestro
        if hasattr(self, "skill_library") and self.skill_library and self.skill_library.skills:
            sorted_skills = sorted(
                self.skill_library.skills.values(),
                key=lambda s: (0 if (s.source_origin or "").lower().startswith("maestro:") else 1, float(s.mastery_level)),
                reverse=True,
            )[:6]
            lines.append("<procedural_skills>")
            for sk in sorted_skills:
                src = (sk.source_origin or "").strip()
                if src.lower().startswith("maestro:"):
                    mentor = src.split(":", 1)[1].strip() or "un compañero"
                    tag = f"HABILIDAD SECUNDARIA · aprendida de {mentor}; NO es tu oficio principal"
                else:
                    tag = "OFICIO PROPIO"
                lines.append(f"  • [{tag}] {sk.name} (maestría {int(sk.mastery_level * 100)}%)")
            lines.append("</procedural_skills>")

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
            "embedding_backend": self.embedding_engine.active_backend,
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
