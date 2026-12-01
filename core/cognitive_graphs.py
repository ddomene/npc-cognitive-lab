"""
Módulo de Grafos Cognitivos Reales (core/cognitive_graphs.py) - v40.
Proyecta el estado vivo y medible de un agente DualSystemNPC (VanguardCognitiveCortex,
BiTemporalMemoryStore, EntityRelation, MemoryProfiler y MemoryEvolutionTracker) en las
4 estructuras esperadas por el Brain Inspector (Web y CLI):
1. Grafo Epistémico Semántico: nodos reales de KnowledgeGraph, hechos bi-temporales y reflexiones.
2. Grafo Causal Episódico: recuerdos reales del córtex (EVENT, DIALOGUE, REFLECTION, SKILL, BACKGROUND).
3. Trayectoria de Evolución Temporal: snapshots reales de MemoryEvolutionTracker.
4. Matriz Modular de Arquitectura Cognitiva: pesos reales en bytes y tokens medidos por MemoryProfiler.
"""
from typing import Dict, List, Any, Optional


class CognitiveGraphGenerator:
    """Proyector de topologías cognitivas reales desde la memoria viva de un agente."""

    PROVENANCE_MAP = {
        "literature": ("literature", "Tratados y Literatura"),
        "empirical": ("empirical", "Práctica Empírica"),
        "direct_experience": ("empirical", "Experiencia Directa"),
        "direct_observation": ("empirical", "Observación Directa"),
        "mentor": ("mentor", "Enseñanza de Mentor / Gremio"),
        "social": ("social", "Transmisión Social"),
        "social_transmission": ("social", "Transmisión Social / Rumor"),
        "deduction": ("epiphany", "Reflexión Inductiva (Sistema 2)"),
        "epiphany": ("epiphany", "Epifanía Existencial"),
        "cognitive_seeding": ("epiphany", "Sembrado Cognitivo Acelerado"),
        "custom_injection": ("epiphany", "Inyección Biográfica Directa"),
    }

    LAYER_STYLE = {
        "episodic_memory": ("#06b6d4", "Flujo real de eventos, diálogos y reflexiones en el Córtex."),
        "epistemic_graph": ("#c084fc", "Conceptos verificados con procedencia y lecturas asimiladas."),
        "procedural_skills": ("#eab308", "Habilidades ejecutables (SkillLibrary) y protocolos de oficio."),
        "social_and_tom": ("#f43f5e", "Dossiers relacionales y modelos de Teoría de la Mente (ToM)."),
        "htn_planner": ("#f59e0b", "Plan jerárquico HTN activo, hitos y adaptaciones ante fallos."),
        "core_memory_blocks": ("#38bdf8", "Bloques de Memoria Central en contexto (<persona>, <human>, <active_task>, <scratchpad>)."),
        "bi_temporal_facts": ("#10b981", "Hechos bi-temporales vigentes e historial superado (as_of)."),
        "entity_relations_graph": ("#ec4899", "Entidades mapeadas y aristas tipadas para Spreading Activation."),
    }

    @classmethod
    def _normalize_provenance(cls, raw_prov: str):
        key = (raw_prov or "empirical").lower()
        return cls.PROVENANCE_MAP.get(key, ("empirical", f"Procedencia: {raw_prov}"))

    @classmethod
    def build_epistemic_graph(cls, npc_profile: Dict[str, Any], agent: Optional[Any] = None) -> Dict[str, Any]:
        """Construye el grafo epistémico real a partir de KnowledgeGraph, BiTemporal y EntityRelations."""
        name = agent.name if agent else npc_profile.get("name", "Habitante")
        nodes: List[Dict[str, Any]] = []
        edges: List[Dict[str, Any]] = []
        seen_ids = set()

        # 1. Nodos del Grafo Epistémico de la CharacterSheet
        if agent and hasattr(agent, "sheet") and hasattr(agent.sheet, "knowledge"):
            for k in agent.sheet.knowledge.nodes.values():
                node_id = f"kg_{k.id}"
                if node_id in seen_ids:
                    continue
                seen_ids.add(node_id)
                prov_key, prov_lbl = cls._normalize_provenance(k.provenance_type)
                nodes.append({
                    "id": node_id,
                    "label": k.topic[:36],
                    "insight": k.insight,
                    "provenance": prov_key,
                    "provenance_label": prov_lbl,
                    "confidence": round(k.confidence, 2),
                    "weight": round(max(0.5, k.confidence), 2),
                    "category": "knowledge_graph",
                    "category_label": "Conocimiento Epistémico",
                    "tags": list(k.tags)
                })

        cortex = getattr(getattr(agent, "memory", None), "cortex", None) if agent else None

        # 2. Hechos Bi-Temporales vigentes del Córtex
        if cortex and hasattr(cortex, "bi_temporal"):
            for fact in cortex.bi_temporal.query_current_facts():
                node_id = f"bt_{fact.id}"
                if node_id in seen_ids:
                    continue
                seen_ids.add(node_id)
                prov_key, prov_lbl = cls._normalize_provenance(fact.source_type)
                nodes.append({
                    "id": node_id,
                    "label": f"{fact.subject}: {fact.predicate}"[:40],
                    "insight": f"{fact.subject} {fact.predicate} {fact.object_value}",
                    "provenance": prov_key,
                    "provenance_label": f"{prov_lbl} (Tick {fact.event_tick})",
                    "confidence": round(fact.confidence, 2),
                    "weight": round(max(0.55, fact.confidence), 2),
                    "category": "bitemporal_fact",
                    "category_label": "Hecho Bi-Temporal Vigente",
                    "tags": list(fact.tags)
                })

        # 3. Reflexiones de Sistema 2 y Habilidades aprendidas
        if cortex:
            for item in cortex.items.values():
                if not item.is_active:
                    continue
                if item.modality == "REFLECTION":
                    node_id = f"ref_{item.id}"
                    if node_id not in seen_ids:
                        seen_ids.add(node_id)
                        nodes.append({
                            "id": node_id,
                            "label": f"Reflexión T-{item.tick}",
                            "insight": item.content,
                            "provenance": "epiphany",
                            "provenance_label": "Síntesis Reflexiva (Sistema 2)",
                            "confidence": round(item.confidence, 2),
                            "weight": round(max(0.7, item.importance), 2),
                            "category": "reflection",
                            "category_label": "Reflexión Sistema 2",
                            "tags": list(item.keywords[:6])
                        })

            if hasattr(cortex, "skill_library") and cortex.skill_library:
                for sk in cortex.skill_library.skills.values():
                    node_id = f"sk_{sk.skill_id}"
                    if node_id not in seen_ids:
                        seen_ids.add(node_id)
                        prov_key = "literature" if "libro" in sk.source_origin.lower() else ("social" if "maestro" in sk.source_origin.lower() else "empirical")
                        nodes.append({
                            "id": node_id,
                            "label": f"Habilidad: {sk.name}"[:40],
                            "insight": f"{sk.description} (Maestría: {int(sk.mastery_level * 100)}%, Prácticas: {sk.times_practiced})",
                            "provenance": prov_key,
                            "provenance_label": f"SkillLibrary ({sk.source_origin})",
                            "confidence": round(max(0.5, sk.mastery_level), 2),
                            "weight": round(max(0.65, sk.mastery_level), 2),
                            "category": "procedural_skill",
                            "category_label": "Habilidad Procedimental",
                            "tags": [sk.category, sk.required_station, "habilidad"]
                        })

        # 4. Aristas reales desde relaciones de entidades y etiquetas compartidas
        seen_edges = set()
        if cortex and cortex.relations and nodes:
            for rel in cortex.relations:
                src_node = None
                dst_node = None
                for n in nodes:
                    blob = (n["label"] + " " + n["insight"] + " " + " ".join(n.get("tags", []))).lower()
                    if src_node is None and rel.source_entity in blob:
                        src_node = n["id"]
                    if dst_node is None and rel.target_entity in blob and n["id"] != src_node:
                        dst_node = n["id"]
                if src_node and dst_node and (src_node, dst_node) not in seen_edges:
                    seen_edges.add((src_node, dst_node))
                    edges.append({
                        "source": src_node,
                        "target": dst_node,
                        "relation": rel.relation_type.lower(),
                        "label": rel.relation_type,
                        "strength": round(rel.weight, 2)
                    })

        # Enlazar nodos que comparten tags o entidades significativas (topología real)
        for i in range(len(nodes)):
            tags_i = set(t.lower() for t in nodes[i].get("tags", []) if len(t) > 3)
            for j in range(i + 1, len(nodes)):
                if (nodes[i]["id"], nodes[j]["id"]) in seen_edges or (nodes[j]["id"], nodes[i]["id"]) in seen_edges:
                    continue
                tags_j = set(t.lower() for t in nodes[j].get("tags", []) if len(t) > 3)
                common = tags_i.intersection(tags_j)
                if common:
                    seen_edges.add((nodes[i]["id"], nodes[j]["id"]))
                    edges.append({
                        "source": nodes[i]["id"],
                        "target": nodes[j]["id"],
                        "relation": "shared_concept",
                        "label": next(iter(common))[:18],
                        "strength": round(min(1.0, 0.45 + 0.15 * len(common)), 2)
                    })

        # Si hay varios nodos desconectados sin aristas, enlazarlos al primer nodo fundacional
        if len(nodes) > 1 and not edges:
            root_id = nodes[0]["id"]
            for n in nodes[1:]:
                edges.append({
                    "source": root_id,
                    "target": n["id"],
                    "relation": "contexto_agente",
                    "label": "Asociado",
                    "strength": 0.65
                })

        avg_conf = round(sum(n["confidence"] for n in nodes) / len(nodes), 2) if nodes else 0.0
        return {
            "agent_name": name,
            "nodes": nodes,
            "edges": edges,
            "total_nodes": len(nodes),
            "total_edges": len(edges),
            "avg_confidence": avg_conf,
            "data_source": "real_cognitive_cortex"
        }

    @classmethod
    def build_episodic_experience_graph(cls, npc_profile: Dict[str, Any], current_tick: int = 0,
                                        agent: Optional[Any] = None) -> Dict[str, Any]:
        """Construye la línea episódica real desde los recuerdos almacenados en VanguardCognitiveCortex."""
        name = agent.name if agent else npc_profile.get("name", "Habitante")
        cortex = getattr(getattr(agent, "memory", None), "cortex", None) if agent else None

        events: List[Dict[str, Any]] = []
        edges: List[Dict[str, Any]] = []
        total_recorded = 0
        pruned_count = 0

        if cortex:
            all_items = list(cortex.items.values())
            total_recorded = len(all_items)
            pruned_count = sum(1 for m in all_items if not m.is_active)

            # Ordenar recuerdos activos cronológicamente por tick y timestamp
            active_items = [
                m for m in all_items
                if m.is_active and m.modality in ("BACKGROUND", "EVENT", "DIALOGUE", "REFLECTION", "SKILL")
            ]
            active_items.sort(key=lambda m: (m.tick, m.timestamp))

            # Mapear reflexiones por su base inductiva
            reflections_by_basis: Dict[str, str] = {}
            for m in active_items:
                if m.modality == "REFLECTION":
                    for base_id in m.metadata.get("inductive_basis", []):
                        reflections_by_basis[str(base_id)] = m.content

            for item in active_items[-20:]:
                layer_label = (
                    "consolidated_permanent"
                    if item.importance >= 0.75 or item.modality in ("REFLECTION", "BACKGROUND", "SKILL")
                    else "working_episodic"
                )
                title_prefix = {
                    "BACKGROUND": "Identidad / Contexto",
                    "EVENT": "Evento Vivido",
                    "DIALOGUE": "Diálogo Registrado",
                    "REFLECTION": "Reflexión Sistema 2",
                    "SKILL": "Aprendizaje Procedimental",
                }.get(item.modality, item.modality)

                events.append({
                    "id": item.id,
                    "tick": item.tick,
                    "title": f"[{title_prefix}] {item.content[:42]}{'...' if len(item.content) > 42 else ''}",
                    "event_text": item.content,
                    "location": npc_profile.get("current_location", "valle"),
                    "emotional_valence": round(item.emotional_valence, 2),
                    "importance": round(item.importance, 2),
                    "reflection_generated": reflections_by_basis.get(item.id, item.content if item.modality == "REFLECTION" else ""),
                    "memory_layer": layer_label,
                    "modality": item.modality,
                    "provenance": item.provenance_type,
                    "impact_on_pad": {
                        "delta_pleasure": round(item.emotional_valence * 0.2, 2),
                        "delta_arousal": round(item.importance * 0.15, 2),
                        "delta_dominance": 0.10 if item.modality == "REFLECTION" else 0.0
                    },
                    "linked_concept": item.associated_entities[0] if item.associated_entities else name.lower()
                })

            # Aristas causales cronológicas y vínculos explícitos desde reflexiones a su base inductiva
            event_ids = {e["id"] for e in events}
            for idx in range(len(events) - 1):
                edges.append({
                    "source": events[idx]["id"],
                    "target": events[idx + 1]["id"],
                    "relation": "secuencia_temporal",
                    "label": f"T-{events[idx]['tick']} -> T-{events[idx + 1]['tick']}"
                })
            for m in active_items[-20:]:
                if m.modality == "REFLECTION":
                    for base_id in m.metadata.get("inductive_basis", []):
                        if base_id in event_ids and m.id in event_ids:
                            edges.append({
                                "source": base_id,
                                "target": m.id,
                                "relation": "sintesis_inductiva",
                                "label": "Induce reflexión"
                            })

        active_total = max(0, total_recorded - pruned_count)
        ret_pct = int(round((active_total / max(1, total_recorded)) * 100)) if total_recorded else 100
        return {
            "agent_name": name,
            "events": events,
            "edges": edges,
            "total_experiences": len(events),
            "total_recorded": total_recorded,
            "pruned_count": pruned_count,
            "retention_rate": f"{ret_pct}% activos ({active_total}/{total_recorded}) | {pruned_count} podados en sueño",
            "data_source": "real_cognitive_cortex"
        }

    @classmethod
    def build_evolution_trajectory(cls, npc_profile: Dict[str, Any], current_tick: int = 0,
                                   history: Optional[List[Any]] = None,
                                   agent: Optional[Any] = None) -> List[Dict[str, Any]]:
        """Construye la curva de evolución temporal a partir de snapshots reales de MemoryEvolutionTracker."""
        trajectory: List[Dict[str, Any]] = []
        snaps = history or []

        for idx, snap in enumerate(snaps[-25:]):
            status = "★ Agencia Autónoma" if snap.autonomy_unlocked else "○ Rutina Activa"
            label = f"Snapshot #{idx + 1} (Ep:{snap.episodic_count} | Hab:{snap.skills_count})"
            trajectory.append({
                "tick": snap.tick,
                "label": label,
                "pleasure": round(snap.pleasure, 2),
                "arousal": round(snap.arousal, 2),
                "dominance": round(snap.dominance, 2),
                "bytes": snap.total_bytes,
                "tokens": snap.total_tokens,
                "episodic_count": snap.episodic_count,
                "insights_count": snap.insights_count,
                "skills_count": snap.skills_count,
                "status": status
            })

        if not trajectory:
            pad = npc_profile.get("pad", {"pleasure": 0.0, "arousal": 0.2, "dominance": 0.0})
            if agent and hasattr(agent, "sheet"):
                pad = {
                    "pleasure": agent.sheet.emotions.current_pad.pleasure,
                    "arousal": agent.sheet.emotions.current_pad.arousal,
                    "dominance": agent.sheet.emotions.current_pad.dominance,
                }
            trajectory.append({
                "tick": current_tick,
                "label": "Estado Inicial Medido",
                "pleasure": round(pad.get("pleasure", 0.0), 2),
                "arousal": round(pad.get("arousal", 0.2), 2),
                "dominance": round(pad.get("dominance", 0.0), 2),
                "bytes": 0,
                "tokens": 0,
                "status": "★ Agencia Autónoma" if (agent and agent.autonomy_unlocked) else "○ Rutina Activa"
            })

        return trajectory

    @classmethod
    def build_cognitive_architecture_matrix(cls, npc_profile: Dict[str, Any],
                                            telemetry: Optional[Any] = None) -> Dict[str, Any]:
        """Desglose real por capas cognitivas medido directamente por MemoryProfiler."""
        layers_out: List[Dict[str, Any]] = []

        if telemetry and getattr(telemetry, "layer_breakdown", None):
            for key, metric in telemetry.layer_breakdown.items():
                color, desc = cls.LAYER_STYLE.get(key, ("#94a3b8", metric.summary_description))
                layers_out.append({
                    "id": f"layer_{key}",
                    "name": metric.layer_name,
                    "function": f"{desc} ({metric.summary_description})",
                    "item_count": metric.item_count,
                    "bytes": metric.raw_bytes,
                    "tokens": metric.estimated_tokens,
                    "status": f"{metric.item_count} elem." if metric.item_count > 0 else "Vacío",
                    "color": color
                })

            return {
                "layers": layers_out,
                "total_bytes": telemetry.total_bytes,
                "total_tokens": telemetry.total_estimated_tokens,
                "saturation_risk": telemetry.saturation_risk,
                "architecture_framework": "Aethelgard v40 Dual-Tier (FastDecisionGate + VanguardCognitiveCortex + LLM Local)",
                "data_source": "real_memory_profiler"
            }

        return {
            "layers": [],
            "total_bytes": 0,
            "total_tokens": 0,
            "architecture_framework": "Aethelgard v40 Dual-Tier",
            "data_source": "uninitialized"
        }
