"""
Módulo del Brain Inspector (core/brain_inspector.py) - Versión 22.
Permite la inspección multidimensional y en tiempo real del "cerebro" y la arquitectura cognitiva
de cualquier NPC tanto programáticamente en Python como de forma visual en la terminal.

Integra:
- Identidad ontológica, Clan/Familia y Residencia Compartida.
- Estado afectivo tridimensional PAD (Mehrabian) con indicadores visuales de barra.
- Homeostasis biológica y pulsiones internas (energía, social, curiosidad, autonomía, shock).
- Psique profunda (anhelos existenciales, sueños, miedos, fobias activables y aversiones).
- GRAFO EPISTÉMICO (Red de Conocimientos, Certezas y Procedencias: Literatura, Empírico, Social, Mentor).
- GRAFO EPISÓDICO (Experiencias vivenciales, valencia afectiva, peso mnémico y reflexiones Sistema 2).
- CURVA DE EVOLUCIÓN TEMPORAL (Evolución de agencia libre, dominancia y memoria).
- Biblioteca de habilidades procedimentales (tipo Voyager).
- Red relacional y Teoría de la Mente (ToM) de 2º orden con sospecha y engaño.
- Telemetría de huella en RAM (bytes) y Token Budget para LLMs locales (Gemma).
"""
import sys
import os
import json
import time
from typing import Dict, List, Any, Optional

class BrainInspector:
    """
    Inspector integral y visualizador del estado cognitivo interno de un NPC.
    """

    @staticmethod
    def _draw_bar(val: float, min_val: float = -1.0, max_val: float = 1.0, length: int = 20, fill_char: str = "■", empty_char: str = "░") -> str:
        """Dibuja una barra visual proporcional para métricas normalizadas."""
        clamped = max(min_val, min(max_val, val))
        ratio = (clamped - min_val) / max(0.0001, (max_val - min_val))
        filled_len = int(round(ratio * length))
        filled_len = max(0, min(length, filled_len))
        return fill_char * filled_len + empty_char * (length - filled_len)

    @classmethod
    def get_full_brain(cls, npc_name: str, world_server, active_agents: Optional[Dict[str, Any]] = None, current_tick: int = 0) -> Optional[Dict[str, Any]]:
        """Obtiene la estructura neuro-cognitiva completa de un NPC."""
        agents = active_agents or {}
        return world_server.get_npc_full_brain(npc_name, active_agents=agents, current_tick=current_tick)

    @classmethod
    def render_ascii_dashboard(cls, brain: Dict[str, Any]) -> str:
        """
        Genera un panel visual denso en formato ASCII para la terminal,
        estructurado como un tablero de telemetría neuro-cognitiva con grafos interactivos.
        """
        name = brain.get("name", "Desconocido")
        family = brain.get("family", "Gremio Libre")
        role = brain.get("role", "Habitante")
        age = brain.get("age", 30)
        gender = brain.get("gender", "N/A")
        cog_style = brain.get("cognitive_style", "Equilibrado")
        core_values = ", ".join(brain.get("core_values", []))
        autonomy = "★ DESPIERTO (Agencia Libre)" if brain.get("autonomy_unlocked") else "○ EN GUION (Rutinario/Pasivo)"
        cur_goal = brain.get("current_goal", "Atender quehaceres habituales")
        residence = brain.get("residence_id", "No asignado")
        workplace = brain.get("workplace_id", "No asignado")
        hobby = brain.get("hobby", "Artesanía")
        
        pad = brain.get("pad", {})
        p = pad.get("pleasure", 0.0)
        a = pad.get("arousal", 0.0)
        d = pad.get("dominance", 0.0)
        emotion_lbl = pad.get("active_emotion_label", "Serenidad")

        drives = brain.get("homeostasis_drives", {})
        energy = drives.get("energy", 1.0)
        social = drives.get("social_need", 0.0)
        curiosity = drives.get("curiosity", 0.0)
        aut_drive = drives.get("autonomy_drive", 0.0)
        shock = drives.get("surprise_charge", 0.0)

        psyche = brain.get("psyche", {})
        longing = psyche.get("existential_longing", "Vivir en paz")
        dreams = psyche.get("dreams_and_hopes", [])
        fears = psyche.get("rational_fears", [])
        phobias = psyche.get("irrational_phobias", [])

        telem = brain.get("memory_telemetry", {})
        total_bytes = telem.get("total_bytes", 0)
        total_tokens = telem.get("total_estimated_tokens", 0)
        sat_risk = telem.get("saturation_risk", "OPTIMAL")

        skills = brain.get("skills", [])
        tom = brain.get("tom_models", [])

        ep_graph = brain.get("epistemic_graph", {})
        ep_nodes = ep_graph.get("nodes", [])
        ep_edges = ep_graph.get("edges", [])

        xp_graph = brain.get("episodic_experience_graph", {})
        xp_events = xp_graph.get("events", [])
        xp_edges = xp_graph.get("edges", [])

        evo_traj = brain.get("evolution_trajectory", [])

        W = 88
        sep = "═" * W
        sub_sep = "─" * W

        lines = [
            sep,
            f"   BRAIN INSPECTOR & TELEMETRÍA NEURO-COGNITIVA: {name.upper()}",
            f"   Clan/Familia: {family} | Rol: {role} | Edad: {age}a ({gender})",
            f"   Residencia: {residence} | Lugar de Trabajo: {workplace}",
            f"   Estado Existencial: {autonomy}",
            sep,
            f"• IDENTIDAD & ESTILO COGNITIVO:",
            f"    Estilo de Pensamiento:  {cog_style}",
            f"    Valores Inquebrantables: {core_values}",
            f"    Afición / Ocio Libre:   {hobby}",
            f"    Propósito / Meta Activa: {cur_goal}",
            sub_sep,
            f"• VECTOR AFECTIVO TRIDIMENSIONAL (Modelo PAD de Mehrabian):",
            f"    Placer/Valencia  (P): [{cls._draw_bar(p, -1, 1, 24)}] {p:+.2f} ({'Bienestar' if p>0 else 'Malestar'})",
            f"    Activación/Estrés(A): [{cls._draw_bar(a,  0, 1, 24)}]  {a:.2f} ({'Alerta/Shock' if a>0.6 else 'Calma'})",
            f"    Dominancia/Poder (D): [{cls._draw_bar(d, -1, 1, 24)}] {d:+.2f} ({'Asertivo/Líder' if d>0.3 else 'Sumiso'})",
            f"    Estado Emocional Cualitativo: ★ {emotion_lbl.upper()} ★",
            sub_sep,
            f"• HOMEOSTASIS Y PULSIONES INTERNAS (Drives biológicos):",
            f"    Energía Vital:         [{cls._draw_bar(energy,    0, 1, 20)}] {energy*100:5.1f}%",
            f"    Necesidad Social:      [{cls._draw_bar(social,    0, 1, 20)}] {social*100:5.1f}%",
            f"    Curiosidad / Tedio:    [{cls._draw_bar(curiosity, 0, 1, 20)}] {curiosity*100:5.1f}%",
            f"    Impulso de Autonomía:  [{cls._draw_bar(aut_drive, 0, 1, 20)}] {aut_drive*100:5.1f}%",
            f"    Carga de Sorpresa:     [{cls._draw_bar(shock,     0, 1, 20)}] {shock*100:5.1f}%",
            sub_sep,
            f"• ESTRUCTURA PSÍQUICA PROFUNDA:",
            f"    Anhelo Existencial:    \"{longing}\""
        ]

        if dreams:
            lines.append("    Sueños y Esperanzas:")
            for d_item in dreams[:2]:
                lines.append(f"      ✦ {d_item}")

        if fears:
            lines.append("    Miedos Racionales:")
            for f_item in fears[:2]:
                lines.append(f"      ⚠ {f_item}")

        if phobias:
            lines.append("    Fobias / Gatillos Traumáticos (Sistema 1):")
            for ph in phobias[:2]:
                trig = ", ".join(ph.get("triggers", []))
                lines.append(f"      ⚡ {ph.get('name')} [Disparadores: {trig}] (Intensidad: {ph.get('intensity', 0.8):.2f})")

        # --- SECCIÓN 1: GRAFO EPISTÉMICO (RED DE CONOCIMIENTOS) ---
        lines.append(sub_sep)
        lines.append(f"• GRAFO EPISTÉMICO: RED DE CONOCIMIENTOS & CERTEZAS ({len(ep_nodes)} Nodos | {len(ep_edges)} Aristas):")
        prov_icons = {"literature": "📚 Literatura", "empirical": "🧪 Empírico", "mentor": "🎓 Mentor/Familia", "social": "🗣️ Social/Rumor"}
        for node in ep_nodes:
            p_icon = prov_icons.get(node.get("provenance"), "💡 Saber")
            conf_bar = cls._draw_bar(node.get("confidence", 0.8), 0, 1, 10, fill_char="█", empty_char="░")
            lines.append(f"    ┌─ [{p_icon}] {node.get('label')} (Certeza: {conf_bar} {node.get('confidence', 0.8)*100:.0f}%)")
            lines.append(f"    │  Insight: \"{node.get('insight')}\"")
            # Mostrar conexiones
            node_edges = [e for e in ep_edges if e.get("source") == node.get("id")]
            if node_edges:
                conn_strs = [f"➔ {e.get('label')} [{e.get('target')}]" for e in node_edges]
                lines.append(f"    └─ Enlaces Epistémicos: {' | '.join(conn_strs)}")
            else:
                lines.append("    └─ (Nodo terminal asimilado)")

        # --- SECCIÓN 2: GRAFO EPISÓDICO (EXPERIENCIAS Y RECUERDOS) ---
        lines.append(sub_sep)
        lines.append(f"• GRAFO EPISÓDICO: MEMORIA VIVENCIAL & REFLEXIONES SISTEMA 2 ({len(xp_events)} Experiencias):")
        for ev in xp_events:
            val = ev.get("emotional_valence", 0.0)
            val_sym = "▲ Positiva" if val > 0 else ("▼ Aversiva" if val < 0 else "■ Neutra")
            val_bar = cls._draw_bar(val, -1, 1, 8, fill_char="■", empty_char="░")
            lines.append(f"    • [Tick {ev.get('tick'):>3}] {ev.get('title')} | Impacto: {ev.get('importance', 0.5)*10:.1f}/10 | Valencia: [{val_bar}] {val_sym}")
            lines.append(f"        Suceso: \"{ev.get('event_text')}\"")
            if ev.get("reflection_generated"):
                lines.append(f"        ✦ Reflexión Inducida (Sistema 2): \"{ev.get('reflection_generated')}\"")

        # --- SECCIÓN 3: CURVA DE EVOLUCIÓN TEMPORAL ---
        lines.append(sub_sep)
        lines.append("• CURVA DE EVOLUCIÓN TEMPORAL (APRENDIZAJE Y ADQUISICIÓN DE AGENCIA LIBRE):")
        lines.append(f"    {'Tick':<8} | {'Dominancia (Agencia)':<22} | {'Afecto (P, A)':<16} | {'Memoria (Bytes/Tokens)':<24} | {'Estado'}")
        lines.append(f"    {'-'*8}-+-{'-'*22}-+-{'-'*16}-+-{'-'*24}-+-{'-'*20}")
        for pt in evo_traj:
            dom_bar = cls._draw_bar(pt.get("dominance", 0.0), -1, 1, 10, fill_char="■", empty_char="░")
            p_val = pt.get("pleasure", 0.0)
            a_val = pt.get("arousal", 0.0)
            lines.append(f"    Tick {pt.get('tick'):<3} | [{dom_bar}] {pt.get('dominance', 0.0):+4.2f}    | P:{p_val:+.1f}, A:{a_val:.1f}   | {pt.get('bytes', 1000):>5} B (~{pt.get('tokens', 120):>3} tok)      | {pt.get('status', 'OK')}")

        # --- SECCIÓN 4: HABILIDADES Y TEORÍA DE LA MENTE ---
        lines.append(sub_sep)
        lines.append(f"• BIBLIOTECA DE HABILIDADES PROCEDIMENTALES (Voyager Style - {len(skills)} Habilidades):")
        for sk in skills[:2]:
            steps_preview = " ➔ ".join(sk.get("steps", [])[:3])
            lines.append(f"    ⚙ {sk.get('name')}: {sk.get('description')}")
            if steps_preview:
                lines.append(f"       Pasos: {steps_preview}")

        lines.append(sub_sep)
        lines.append(f"• TEORÍA DE LA MENTE (ToM) & RELACIONES SOCIALES ({len(tom)} Modelos de Vecinos):")
        if tom:
            for tm in tom[:3]:
                sosp = tm.get("suspicion_level", 0.0)
                sosp_bar = cls._draw_bar(sosp, 0, 1, 8, fill_char="■", empty_char="░")
                lines.append(f"    👤 Hacia {tm.get('target_name')}: Intención = \"{tm.get('inferred_role_intent')}\" | Sospecha: [{sosp_bar}] {sosp*100:3.0f}%")
        else:
            lines.append("    (Modelos ToM de 2º orden en reposo contextual)")

        # --- SECCIÓN 5: BLOQUES DE MEMORIA CENTRAL EN CONTEXTO (LETTA / MEMGPT STYLE) ---
        core_blocks = brain.get("core_memory_blocks", {})
        if core_blocks:
            lines.append(sub_sep)
            lines.append(f"• BLOQUES DE MEMORIA CENTRAL EN CONTEXTO (Letta / MemGPT Style - {len(core_blocks)} Bloques):")
            for b_lbl, b_data in core_blocks.items():
                val_snippet = b_data.get("value", "").replace("\n", " ")[:70]
                lines.append(f"    📦 <{b_lbl}> [{b_data.get('chars_current', 0)}/{b_data.get('char_limit', 1000)} car.]: \"{val_snippet}...\"")

        # --- SECCIÓN 6: MEMORIA BI-TEMPORAL & AUDITORÍA DE HECHOS (ZEP GRAPHITI STYLE) ---
        bt_data = brain.get("bi_temporal_facts", {})
        facts_list = bt_data.get("facts", [])
        if facts_list:
            lines.append(sub_sep)
            lines.append(f"• MEMORIA BI-TEMPORAL & HECHOS HISTÓRICOS (Zep Graphiti Style - {len(facts_list)} Hechos Registrados):")
            for f_item in facts_list[:4]:
                st_sym = "🟢 VIGENTE" if f_item.get("is_current") else f"🔴 SUPERADO (Hasta T-{f_item.get('valid_until_tick')})"
                lines.append(f"    • [{st_sym}] {f_item.get('subject')} -> {f_item.get('predicate')}: '{f_item.get('object_value')}' (Certeza: {int(f_item.get('confidence', 0.9)*100)}%)")

        # --- SECCIÓN 7: GRAFO RELACIONAL DE ENTIDADES (COGNEE / MEM0 STYLE) ---
        ent_rels = brain.get("entity_relations", [])
        if ent_rels:
            lines.append(sub_sep)
            lines.append(f"• GRAFO RELACIONAL DE ENTIDADES & SPREADING ACTIVATION (Cognee / Mem0 Style - {len(ent_rels)} Aristas):")
            for rel in ent_rels[:3]:
                sent_sym = "▲" if rel.get("sentiment", 0) > 0 else ("▼" if rel.get("sentiment", 0) < 0 else "■")
                lines.append(f"    🔗 {rel.get('source_entity').capitalize()} --[{rel.get('relation_type')} (Fuerza:{rel.get('weight', 1.0):.2f} {sent_sym})]--> {rel.get('target_entity').capitalize()} ({rel.get('notes', '')})")

        lines.append(sub_sep)
        lines.append(f"• TELEMETRÍA DE MEMORIA EN RAM & TOKENS GEMMA:")
        lines.append(f"    Huella Total en RAM:   {total_bytes:,} bytes (~{total_bytes/1024:.2f} KB)")
        lines.append(f"    Token Budget Estimado: ~{total_tokens} tokens")
        lines.append(f"    Riesgo de Saturación:  [{sat_risk}] (Latencia de inferencia ultrabaja garantizada)")
        lines.append(sep)

        return "\n".join(lines)
