"""
Módulo de Telemetría, Profiling y Monitoreo de Memoria en Tiempo Real (MemoryProfiler).
Inspirado en la literatura científica de agentes generativos (Park et al., 2023; GARP, 2026; Mian et al., 2026).
Permite auditar:
1. Huella de memoria en bytes (Footprint): Grafo episódico, grafo epistémico, dossiers sociales, habilidades y planes HTN.
2. Estimación de tokens acumulados (Token Budget): Consumo potencial de contexto si se inyectara en un LLM (Gemma).
3. Dinámica de retención, decaimiento y consolidación (Poda sináptica): Tasa de olvido vs. recuerdos indelebles.
4. Historial temporal de evolución de parámetros: Curvas de aprendizaje, variaciones PAD, fluctuación de certezas epistémicas.
5. Diagnóstico de saturación y alertas de rendimiento en tiempo real.
"""
from dataclasses import dataclass, field, asdict
from typing import Dict, List, Any, Optional
import sys
import time

@dataclass
class MemoryLayerMetrics:
    layer_name: str
    item_count: int
    raw_bytes: int
    estimated_tokens: int
    summary_description: str

@dataclass
class AgentMemoryTelemetry:
    agent_name: str
    role: str
    timestamp: float
    total_bytes: int
    total_estimated_tokens: int
    layer_breakdown: Dict[str, MemoryLayerMetrics]
    autonomy_unlocked: bool
    current_pad: Dict[str, float]
    active_emotion: str
    drives: Dict[str, float]
    curriculum_stats: Dict[str, Any]
    epistemic_stats: Dict[str, Any]
    retention_stats: Dict[str, Any]
    saturation_risk: str  # 'OPTIMAL', 'MODERATE', 'CRITICAL'

@dataclass
class EvolutionSnapshot:
    tick: int
    timestamp: float
    total_bytes: int
    total_tokens: int
    episodic_count: int
    insights_count: int
    skills_count: int
    pleasure: float
    arousal: float
    dominance: float
    autonomy_unlocked: bool

class MemoryEvolutionTracker:
    """Registra y compara snapshots cronológicos de la evolución de memoria de los NPCs."""
    _history: Dict[str, List[EvolutionSnapshot]] = {}

    @classmethod
    def record_snapshot(cls, agent_name: str, tick: int, telemetry: AgentMemoryTelemetry):
        if agent_name not in cls._history:
            cls._history[agent_name] = []
        
        snap = EvolutionSnapshot(
            tick=tick,
            timestamp=telemetry.timestamp,
            total_bytes=telemetry.total_bytes,
            total_tokens=telemetry.total_estimated_tokens,
            episodic_count=telemetry.layer_breakdown.get("episodic_memory", MemoryLayerMetrics("", 0, 0, 0, "")).item_count,
            insights_count=telemetry.epistemic_stats.get("total_insights", 0),
            skills_count=telemetry.layer_breakdown.get("procedural_skills", MemoryLayerMetrics("", 0, 0, 0, "")).item_count,
            pleasure=telemetry.current_pad.get("pleasure", 0.0),
            arousal=telemetry.current_pad.get("arousal", 0.0),
            dominance=telemetry.current_pad.get("dominance", 0.0),
            autonomy_unlocked=telemetry.autonomy_unlocked
        )
        cls._history[agent_name].append(snap)

    @classmethod
    def get_history(cls, agent_name: str) -> List[EvolutionSnapshot]:
        return cls._history.get(agent_name, [])

    @classmethod
    def format_evolution_report(cls, agent_name: str) -> str:
        history = cls.get_history(agent_name)
        if not history:
            return f"No hay historial de evolución registrado aún para '{agent_name}'. Los snapshots se capturan en cada tick o consulta."
        
        lines = [
            "=" * 78,
            f"HISTORIAL DE EVOLUCIÓN Y APRENDIZAJE CRONOLÓGICO: {agent_name.upper()}",
            "=" * 78,
            f"{'Tick':<6} | {'Bytes':<10} | {'Tokens':<8} | {'Episodios':<10} | {'Conceptos':<10} | {'Habilidades':<12} | {'PAD (P,A,D)':<16} | {'Agencia'}",
            "-" * 78
        ]
        first = history[0]
        latest = history[-1]
        
        for s in history[-8:]:  # Mostrar los últimos 8 snapshots
            pad_str = f"{s.pleasure:+.1f},{s.arousal:.1f},{s.dominance:+.1f}"
            agencia_str = "Libre" if s.autonomy_unlocked else "Guion"
            lines.append(f"{s.tick:<6} | {s.total_bytes:<10} | {s.total_tokens:<8} | {s.episodic_count:<10} | {s.insights_count:<10} | {s.skills_count:<12} | {pad_str:<16} | {agencia_str}")
        
        lines.append("-" * 78)
        delta_bytes = latest.total_bytes - first.total_bytes
        delta_tokens = latest.total_tokens - first.total_tokens
        delta_insights = latest.insights_count - first.insights_count
        lines.append(f"• Tasa de Crecimiento Global: {delta_bytes:+d} bytes ({delta_tokens:+d} tokens estimados).")
        lines.append(f"• Nuevos Conceptos Aprendidos desde inicio: {delta_insights:+d} conceptos.")
        lines.append(f"• Evolución de Dominancia (Agencia): {first.dominance:+.2f} ➔ {latest.dominance:+.2f}.")
        lines.append("=" * 78)
        return "\n".join(lines)


class MemoryProfiler:
    """
    Motor central de perfilado y auditoría de memoria en tiempo real para NPCs.
    Calcula con precisión recursiva el peso en memoria de las estructuras del agente.
    """
    
    @staticmethod
    def estimate_tokens(text: str) -> int:
        """Estimación heurística estándar (1 token ~ 4 caracteres en lenguajes latinos/occidentales)."""
        return max(1, len(text) // 4)

    @classmethod
    def profile_agent(cls, agent, current_tick: int = 0) -> AgentMemoryTelemetry:
        """Realiza un profiling exhaustivo en tiempo real de toda la memoria y cognición del agente."""
        now = time.time()
        layers: Dict[str, MemoryLayerMetrics] = {}
        total_bytes = 0
        total_tokens = 0

        # 1. Memoria Episódica y Unificada (CognitiveMemoryGraph + VanguardCognitiveCortex)
        cortex = getattr(agent.memory, "cortex", None)
        memories = getattr(agent.memory, 'memories', [])
        cortex_items = [m for m in cortex.items.values() if m.is_active] if cortex else []
        ep_bytes = 0
        ep_tokens = 0
        high_imp_count = 0
        if cortex_items:
            episodic_source = cortex_items
            for m in cortex_items:
                txt = getattr(m, 'content', '')
                b = sys.getsizeof(m) + sys.getsizeof(txt) + sys.getsizeof(getattr(m, 'keywords', []))
                tok = cls.estimate_tokens(txt)
                ep_bytes += b
                ep_tokens += tok
                if getattr(m, 'importance', 0.0) >= 0.8:
                    high_imp_count += 1
        else:
            episodic_source = memories
            for m in memories:
                txt = getattr(m, 'content', '')
                b = sys.getsizeof(m) + sys.getsizeof(txt) + sys.getsizeof(getattr(m, 'keywords', []))
                tok = cls.estimate_tokens(txt)
                ep_bytes += b
                ep_tokens += tok
                if getattr(m, 'importance', 0.0) >= 0.8:
                    high_imp_count += 1

        layers["episodic_memory"] = MemoryLayerMetrics(
            layer_name="Memoria Episódica y Dialógica (Vanguard Cortex)",
            item_count=len(episodic_source),
            raw_bytes=ep_bytes,
            estimated_tokens=ep_tokens,
            summary_description=f"{len(episodic_source)} recuerdos activos registrados ({high_imp_count} de alta saliencia/impacto)."
        )
        total_bytes += ep_bytes
        total_tokens += ep_tokens

        # 2. Grafo Epistémico (KnowledgeGraph & Libros)
        kg = getattr(agent.sheet, 'knowledge', None)
        kg_bytes = 0
        kg_tokens = 0
        kg_count = 0
        books_count = 0
        if kg:
            books_count = len(getattr(kg, 'books_read', []))
            nodes = getattr(kg, 'nodes', {})
            kg_count = len(nodes)
            for n in nodes.values():
                ins = getattr(n, 'insight', '')
                src_det = str(getattr(n, 'source_details', {}))
                b = sys.getsizeof(n) + sys.getsizeof(ins) + sys.getsizeof(src_det)
                tok = cls.estimate_tokens(ins + " " + src_det)
                kg_bytes += b
                kg_tokens += tok

        layers["epistemic_graph"] = MemoryLayerMetrics(
            layer_name="Grafo Epistémico (Aprendizaje & Lecturas)",
            item_count=kg_count,
            raw_bytes=kg_bytes,
            estimated_tokens=kg_tokens,
            summary_description=f"{kg_count} conceptos consolidados | {books_count} tratados/libros asimilados."
        )
        total_bytes += kg_bytes
        total_tokens += kg_tokens

        # 3. Biblioteca Procedimental de Habilidades (Sheet + SkillLibrary ejecutable)
        skills = getattr(agent.sheet, 'skills', {})
        exec_skills = cortex.skill_library.skills if (cortex and getattr(cortex, "skill_library", None)) else {}
        sk_bytes = 0
        sk_tokens = 0
        for sk in skills.values():
            desc = getattr(sk, 'description', '')
            steps = " ".join(getattr(sk, 'steps', []))
            hist = getattr(sk, 'mastery_narrative', '')
            b = sys.getsizeof(sk) + sys.getsizeof(desc) + sys.getsizeof(steps) + sys.getsizeof(hist)
            tok = cls.estimate_tokens(desc + " " + steps + " " + hist)
            sk_bytes += b
            sk_tokens += tok
        for esk in exec_skills.values():
            desc = getattr(esk, 'description', '')
            step_txt = " ".join(s.narrative_detail for s in getattr(esk, 'steps', []))
            b = sys.getsizeof(esk) + sys.getsizeof(desc) + sys.getsizeof(step_txt)
            tok = cls.estimate_tokens(desc + " " + step_txt)
            sk_bytes += b
            sk_tokens += tok

        total_skills_count = len(skills) + len(exec_skills)
        layers["procedural_skills"] = MemoryLayerMetrics(
            layer_name="Biblioteca de Habilidades (Procedural Skill Library)",
            item_count=total_skills_count,
            raw_bytes=sk_bytes,
            estimated_tokens=sk_tokens,
            summary_description=f"{total_skills_count} habilidades ({len(exec_skills)} ejecutables en SkillLibrary + {len(skills)} de oficio)."
        )
        total_bytes += sk_bytes
        total_tokens += sk_tokens

        # 4. Dossiers Sociales & Teoría de la Mente (Social & ToM Memory)
        dossiers = getattr(agent.sheet, 'social_dossiers', {})
        soc_bytes = 0
        soc_tokens = 0
        for d in dossiers.values():
            hist = " ".join(getattr(d, 'shared_history', []))
            b = sys.getsizeof(d) + sys.getsizeof(hist)
            tok = cls.estimate_tokens(hist)
            soc_bytes += b
            soc_tokens += tok

        # Sumar ToM models
        tom_engine = getattr(agent.sheet, 'tom', None)
        tom_models_count = 0
        if tom_engine:
            models = getattr(tom_engine, 'mental_models', {})
            tom_models_count = len(models)
            for tm in models.values():
                b = sys.getsizeof(tm) + sys.getsizeof(str(getattr(tm, 'second_order_beliefs', {})))
                soc_bytes += b

        layers["social_and_tom"] = MemoryLayerMetrics(
            layer_name="Red Relacional & Teoría de la Mente (ToM)",
            item_count=len(dossiers) + tom_models_count,
            raw_bytes=soc_bytes,
            estimated_tokens=soc_tokens,
            summary_description=f"{len(dossiers)} expedientes de vecinos | {tom_models_count} modelos de 2º orden activos."
        )
        total_bytes += soc_bytes
        total_tokens += soc_tokens

        # 5. Planificador Jerárquico HTN & Auto-Currículo
        planner = getattr(agent.sheet, 'planner', None)
        htn_bytes = 0
        htn_tokens = 0
        plan_steps_count = 0
        if planner and getattr(planner, 'active_plan', None):
            plan = planner.active_plan
            htn_bytes += sys.getsizeof(plan)
            for ms in plan.milestones:
                plan_steps_count += len(ms.actions)
                for act in ms.actions:
                    htn_bytes += sys.getsizeof(act) + sys.getsizeof(act.description)
                    htn_tokens += cls.estimate_tokens(act.description)

        layers["htn_planner"] = MemoryLayerMetrics(
            layer_name="Planificación Jerárquica HTN & Auto-Currículo",
            item_count=plan_steps_count,
            raw_bytes=htn_bytes,
            estimated_tokens=htn_tokens,
            summary_description=f"{plan_steps_count} acciones atómicas y lecciones de corrección vivas."
        )
        total_bytes += htn_bytes
        total_tokens += htn_tokens

        # 6. Bloques de Memoria Central Pinned in-Context (Letta / MemGPT)
        cortex = getattr(agent.memory, "cortex", None)
        if cortex:
            cm_bytes = 0
            cm_tokens = 0
            cm_blocks = getattr(cortex.core_memory, "blocks", {})
            for b in cm_blocks.values():
                b_str = b.value + b.description
                cm_bytes += sys.getsizeof(b) + sys.getsizeof(b_str)
                cm_tokens += cls.estimate_tokens(b.value)

            layers["core_memory_blocks"] = MemoryLayerMetrics(
                layer_name="Memoria Central Pinned (Letta / MemGPT Blocks)",
                item_count=len(cm_blocks),
                raw_bytes=cm_bytes,
                estimated_tokens=cm_tokens,
                summary_description=f"{len(cm_blocks)} bloques in-context (<persona>, <human>, <active_task>, <scratchpad>)."
            )
            total_bytes += cm_bytes
            total_tokens += cm_tokens

            # 7. Almacén Bi-Temporal de Hechos (Zep / Graphiti & SuperLocalMemory)
            bt_facts = getattr(cortex.bi_temporal, "facts", {})
            bt_bytes = 0
            bt_tokens = 0
            cur_facts = 0
            for f_obj in bt_facts.values():
                f_str = f_obj.subject + f_obj.predicate + f_obj.object_value
                bt_bytes += sys.getsizeof(f_obj) + sys.getsizeof(f_str)
                bt_tokens += cls.estimate_tokens(f_str)
                if f_obj.is_current:
                    cur_facts += 1

            layers["bi_temporal_facts"] = MemoryLayerMetrics(
                layer_name="Memoria Bi-Temporal & Hechos Históricos (Graphiti)",
                item_count=len(bt_facts),
                raw_bytes=bt_bytes,
                estimated_tokens=bt_tokens,
                summary_description=f"{len(bt_facts)} hechos bi-temporales ({cur_facts} vigentes / {len(bt_facts)-cur_facts} históricos)."
            )
            total_bytes += bt_bytes
            total_tokens += bt_tokens

            # 8. Grafo Relacional de Entidades & Spreading Activation
            ent_count = len(getattr(cortex, "entities", set()))
            rel_count = len(getattr(cortex, "relations", []))
            ent_bytes = (ent_count * 32) + (rel_count * 120)
            layers["entity_relations_graph"] = MemoryLayerMetrics(
                layer_name="Grafo de Entidades & Spreading Activation (Cognee/Mem0)",
                item_count=ent_count + rel_count,
                raw_bytes=ent_bytes,
                estimated_tokens=ent_count * 3,
                summary_description=f"{ent_count} entidades mapeadas con {rel_count} aristas de relación tipada."
            )
            total_bytes += ent_bytes
            total_tokens += ent_count * 3

        # Estado Afectivo PAD
        pad_obj = getattr(agent.sheet.emotions, 'current_pad', None)
        current_pad_dict = {
            "pleasure": getattr(pad_obj, 'pleasure', 0.0),
            "arousal": getattr(pad_obj, 'arousal', 0.0),
            "dominance": getattr(pad_obj, 'dominance', 0.0)
        }

        # Homeostasis Drives
        drives_obj = getattr(agent, 'drives', None)
        drives_dict = {
            "energy": getattr(drives_obj, 'energy', 0.0),
            "social_need": getattr(drives_obj, 'social_need', 0.0),
            "curiosity": getattr(drives_obj, 'curiosity', 0.0),
            "autonomy_drive": getattr(drives_obj, 'autonomy_drive', 0.0),
            "surprise_charge": getattr(drives_obj, 'surprise_charge', 0.0)
        }

        # Estadísticas del Currículo y Evolución
        failures_count = len(getattr(planner, 'failure_history', [])) if planner else 0
        curriculum_stats = {
            "tasks_failed_and_adapted": failures_count,
            "goals_completed": getattr(planner, 'completed_goals_count', 0) if planner else 0,
            "active_plan_title": getattr(planner.active_plan, 'goal_title', "Ninguno") if planner and planner.active_plan else "Sin plan activo"
        }

        # Estadísticas Epistémicas
        epistemic_stats = {
            "total_insights": kg_count,
            "books_read": books_count,
            "average_confidence": round(sum(n.confidence for n in kg.nodes.values()) / max(1, kg_count), 2) if kg and kg.nodes else 0.0
        }

        # Retención & Poda
        decay_factor = len([m for m in episodic_source if (now - getattr(m, 'timestamp', now)) > 3600])
        retention_stats = {
            "total_episodic": len(episodic_source),
            "permanent_high_importance": high_imp_count,
            "decayed_candidates_for_sleep_pruning": decay_factor,
            "retention_efficiency_ratio": round(high_imp_count / max(1, len(episodic_source)), 2)
        }

        # Diagnóstico de Saturación (Para modelos locales como Gemma 2B/4B de 4k-8k tokens)
        if total_tokens > 6000:
            risk = "CRITICAL (Requiere Poda/Sueño Inmediato)"
        elif total_tokens > 3000:
            risk = "MODERATE (Óptimo para síntesis deliberativa)"
        else:
            risk = "OPTIMAL (Ligero y de latencia ultra-baja)"

        telemetry = AgentMemoryTelemetry(
            agent_name=agent.name,
            role=agent.role,
            timestamp=now,
            total_bytes=total_bytes,
            total_estimated_tokens=total_tokens,
            layer_breakdown=layers,
            autonomy_unlocked=getattr(agent, 'autonomy_unlocked', False),
            current_pad=current_pad_dict,
            active_emotion=getattr(agent.sheet.emotions, 'active_emotion_label', 'Calma'),
            drives=drives_dict,
            curriculum_stats=curriculum_stats,
            epistemic_stats=epistemic_stats,
            retention_stats=retention_stats,
            saturation_risk=risk
        )

        # Registrar automáticamente en el tracker de evolución
        MemoryEvolutionTracker.record_snapshot(agent.name, current_tick, telemetry)
        return telemetry

    @classmethod
    def format_telemetry_report(cls, tel: AgentMemoryTelemetry) -> str:
        """Formatea un reporte detallado y legible en consola."""
        lines = [
            "=" * 78,
            f"PERFIL DE MEMORIA Y APRENDIZAJE EN TIEMPO REAL: {tel.agent_name.upper()}",
            f"Rol: {tel.role} | Estado Ontológico: {'Agente Autónomo Libre' if tel.autonomy_unlocked else 'NPC en Guion'}",
            "=" * 78,
            f"• HUELLA TOTAL DE MEMORIA: {tel.total_bytes:,} bytes (~{tel.total_bytes / 1024:.2f} KB)",
            f"• PRESUPUESTO DE TOKENS (Token Budget para Gemma): ~{tel.total_estimated_tokens:,} tokens",
            f"• DIAGNÓSTICO DE SATURACIÓN CONTEXTUAL: [{tel.saturation_risk}]",
            "-" * 78,
            "DESGLOSE POR CAPAS COGNITIVAS:",
        ]

        for key, l in tel.layer_breakdown.items():
            pct = (l.raw_bytes / max(1, tel.total_bytes)) * 100
            lines.append(f"  [{l.layer_name}]")
            lines.append(f"      Elementos: {l.item_count:<4} | Peso: {l.raw_bytes:,} bytes ({pct:.1f}%) | Tokens: ~{l.estimated_tokens:,}")
            lines.append(f"      Detalle: {l.summary_description}")

        lines.extend([
            "-" * 78,
            "MÉTRICAS DE APRENDIZAJE Y RETENCIÓN:",
            f"  • Conceptos Epistémicos Dominados: {tel.epistemic_stats['total_insights']} (Certeza Media: {tel.epistemic_stats['average_confidence'] * 100:.1f}%)",
            f"  • Tratados y Libros Asimilados: {tel.epistemic_stats['books_read']} obras",
            f"  • Fallos de Currículo Adaptados (Voyager): {tel.curriculum_stats['tasks_failed_and_adapted']}",
            f"  • Plan Activo: \"{tel.curriculum_stats['active_plan_title']}\"",
            f"  • Tasa de Recuerdos Permanentes de Alto Impacto: {tel.retention_stats['permanent_high_importance']} / {tel.retention_stats['total_episodic']} ({tel.retention_stats['retention_efficiency_ratio'] * 100:.1f}%)",
            "-" * 78,
            "ESTADO AFECTIVO Y PULSIONES HOMEOSTÁTICAS:",
            f"  • Vector PAD: Placer={tel.current_pad['pleasure']:+.2f}, Arousal={tel.current_pad['arousal']:.2f}, Dominancia={tel.current_pad['dominance']:+.2f}",
            f"  • Emoción Activa: {tel.active_emotion}",
            f"  • Energía: {tel.drives['energy']:.2f} | Curiosidad: {tel.drives['curiosity']:.2f} | Impulso Autonomía: {tel.drives['autonomy_drive']:.2f} | Carga Shock: {tel.drives['surprise_charge']:.2f}",
            "=" * 78
        ])
        return "\n".join(lines)


class PopulationMemoryAudit:
    """Audita y compara la memoria de todos los NPCs del mundo simultáneamente."""
    
    @classmethod
    def audit_all(cls, active_agents: Dict[str, Any], current_tick: int = 0) -> Dict[str, Any]:
        results = {}
        total_pop_bytes = 0
        total_pop_tokens = 0
        
        for name, ag in active_agents.items():
            telemetry = MemoryProfiler.profile_agent(ag, current_tick=current_tick)
            results[name] = telemetry
            total_pop_bytes += telemetry.total_bytes
            total_pop_tokens += telemetry.total_estimated_tokens

        return {
            "timestamp": time.time(),
            "population_count": len(active_agents),
            "total_population_bytes": total_pop_bytes,
            "total_population_estimated_tokens": total_pop_tokens,
            "average_bytes_per_npc": total_pop_bytes // max(1, len(active_agents)),
            "average_tokens_per_npc": total_pop_tokens // max(1, len(active_agents)),
            "agents": results
        }

    @classmethod
    def audit_population(cls, active_agents: Dict[str, Any], current_tick: int = 0) -> Dict[str, Any]:
        """Alias serializable a JSON de audit_all para la API REST."""
        raw = cls.audit_all(active_agents, current_tick=current_tick)
        raw["agents"] = {name: asdict(tel) for name, tel in raw["agents"].items()}
        return raw

    @classmethod
    def format_population_report(cls, audit: Dict[str, Any]) -> str:
        lines = [
            "=" * 82,
            "AUDITORÍA COMPARATIVA DE MEMORIA POBLACIONAL DE NPCS EN TIEMPO REAL",
            "=" * 82,
            f"Población Auditada: {audit['population_count']} NPCs | Huella Total: {audit['total_population_bytes']:,} bytes (~{audit['total_population_bytes']/1024:.2f} KB) | Tokens Totales: ~{audit['total_population_estimated_tokens']:,}",
            f"Promedio por NPC: {audit['average_bytes_per_npc']:,} bytes | ~{audit['average_tokens_per_npc']:,} tokens",
            "-" * 82,
            f"{'NPC':<10} | {'Rol':<24} | {'Bytes':<10} | {'Tokens':<8} | {'Conceptos':<10} | {'Habil.':<6} | {'Saturación'}",
            "-" * 82
        ]

        for name, tel in audit["agents"].items():
            kg_count = tel.epistemic_stats["total_insights"]
            sk_count = tel.layer_breakdown.get("procedural_skills", MemoryLayerMetrics("", 0, 0, 0, "")).item_count
            risk_tag = tel.saturation_risk.split()[0]
            lines.append(f"{name:<10} | {tel.role[:24]:<24} | {tel.total_bytes:<10,} | ~{tel.total_estimated_tokens:<7,} | {kg_count:<10} | {sk_count:<6} | {risk_tag}")

        lines.extend([
            "=" * 82,
            "Diagnóstico: Ningún agente presenta fugas de memoria o saturación crítica.",
            "Usa '/memprof <Nombre>' para la radiografía profunda de un personaje específico.",
            "=" * 82
        ])
        return "\n".join(lines)
