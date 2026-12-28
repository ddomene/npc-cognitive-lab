"""
Servicio de Chat Acústico de Sala (/say) y Susurro Directo (/whisper) (core/services/chat_service.py).
Mantiene el desacoplamiento lock-free de E/S de red hacia el LLM local introducido en el Bloque 1.
"""
from dataclasses import asdict
from typing import Any, Dict, List, Optional
import logging
import time

from core.conversational_arbiter import ConversationalArbiter
from core.decision_gating import FastDecisionGate
from core.reputation_commerce import SocialReputationEngine
from core.services import era_world_service as _era_world_service
from core.world_catalog import LocationSpace
from memory.memory_tools import MemoryToolExecutor

logger = logging.getLogger(__name__)


def broadcast_general_room_chat(ws, location_id: str, player_name: str, message: str) -> Dict[str, Any]:
    """
    Chat General de Sala gobernado por el Árbitro de Turnos e Iniciativa (ConversationalArbiter).
    Evita el 'efecto coro': selecciona al Hablante Principal por saliencia pragmática,
    un Comentarista Secundario si procede, y asigna micro-reacciones ambientales a los demás.
    Desacopla la E/S de red hacia el LLM local fuera de `ws.state_lock` para no bloquear
    las lecturas concurrentes del servidor HTTP.
    """
    # FASE 1 (con lock): Resolver sala, arbitraje, hidratación del hablante primario y briefing cognitivo
    with ws.state_lock:
        loc = ws.locations.get(location_id)
        if not loc:
            return {"error": f"Ubicación '{location_id}' no encontrada."}
        ws.simulation.set_player_focus_location(location_id)

        present_npcs = [ws.npcs[n] for n in loc.occupants if n in ws.npcs]
        if not present_npcs:
            time_str = ws.chronos.formatted_time
            is_night = ws.chronos.is_night
            if is_night:
                if "taberna" in loc.id or "comedor" in loc.id or loc.space_type == "commercial":
                    echo_text = (
                        f"Tus palabras resuenan en la penumbra silenciosa de {loc.name} [{time_str}]. "
                        f"El establecimiento está completamente cerrado y a oscuras. Las mesas están desiertas, los bancos recogidos sobre los tablones "
                        f"y el fogón apagado en cenizas frías. Nadie responde; todo el mundo se ha retirado a dormir a sus aposentos."
                    )
                else:
                    echo_text = (
                        f"Tus palabras resuenan en la penumbra de {loc.name} [{time_str}]. "
                        f"No hay nadie en la estancia para responderte a estas horas de la noche; los habitantes duermen al abrigo de sus hogares."
                    )
            else:
                echo_text = (
                    f"Tus palabras resuenan en el silencio de {loc.name} [{time_str}]. "
                    f"No hay nadie presente en la estancia en este momento para responderte."
                )
            return {
                "location_name": loc.name,
                "speaker": player_name,
                "mode": "general_room_chat",
                "message": message,
                "audience_size": 0,
                "empty_room": True,
                "empty_room_echo": echo_text,
                "primary_speaker": None,
                "secondary_speaker": None,
                "npc_responses": [],
                "ambient_reactions": []
            }

        loc_snapshot = asdict(loc)
        loc_name = loc.name
        loc_region = loc.region
        audience_size = len(present_npcs)
        history_snapshot = list(ws.location_dialogue_history.get(location_id, []))
        arbitration = ConversationalArbiter.arbitrate_turn_taking(
            present_npcs, message, loc_snapshot, conversation_history=history_snapshot
        )
        primary = dict(arbitration["primary_speaker"]) if arbitration["primary_speaker"] else None
        secondary = dict(arbitration["secondary_speaker"]) if arbitration["secondary_speaker"] else None
        ambient = arbitration["ambient_actors"]
        domain = arbitration["domain"]

        primary_resp: Optional[Dict[str, Any]] = None
        primary_needs_llm = False
        primary_resolved_by_gate = False
        primary_gate_verdict: str = ""
        primary_profile: Dict[str, Any] = {}
        primary_ctx_loc: Dict[str, Any] = {}
        primary_briefing: str = ""

        if primary:
            ag_primary = ws.get_or_create_full_agent(primary["name"])
            primary_cortex = getattr(ag_primary.memory, "cortex", None) if ag_primary else None
            primary_profile = {**primary, "cortex": primary_cortex, "psyche": ag_primary.sheet.psyche if ag_primary else None}
            atmo_snap = ws.chronos.get_atmospheric_state(loc_region)
            cur_tick = ws.chronos.tick
            era_tech_p = _era_world_service.build_era_and_tech_briefing(ws, primary["name"], query=message)
            era_cur = getattr(getattr(ws, "era_package", None), "currency", None)
            primary_ctx_loc = {
                **loc_snapshot,
                "tick": cur_tick,
                "atmosphere": atmo_snap,
                "era_tech_context": era_tech_p["briefing_text"],
                "known_technologies": era_tech_p["known_technologies"],
                "monuments": era_tech_p.get("monuments", []),
                "family_narratives": era_tech_p.get("family_narratives", []),
                "recent_history_notes": era_tech_p.get("recent_history_notes", []),
                "era_id": getattr(getattr(ws, "era_package", None), "era_id", "aethelgard_medieval"),
                "era_name": era_tech_p["era_name"],
                "year_str": era_tech_p["year_str"],
                "currency_name": era_cur.name if era_cur else "Monedas de Plata",
                "currency_symbol": era_cur.symbol if era_cur else "MP",
            }

            # Evaluación previa por Fast Decision Gate (Hindsight & GARP style: 0ms, 0 tokens)
            gate_eval = FastDecisionGate.evaluate_request(
                npc_profile=primary_profile,
                user_message=message,
                location_context={
                    **loc_snapshot,
                    "tick": cur_tick,
                    "player_name": player_name,
                    "world_name": era_tech_p.get("era_name", "Aethelgard"),
                    "currency_name": era_cur.name if era_cur else "Monedas de Plata",
                    "currency_symbol": era_cur.symbol if era_cur else "MP",
                },
                cortex=primary_cortex,
                conversation_history=history_snapshot,
                agent_obj=ag_primary
            )
            if gate_eval.verdict != "ESCALATE_TO_SYSTEM2" and gate_eval.direct_speech:
                primary_resolved_by_gate = True
                primary_gate_verdict = gate_eval.verdict
                primary_resp = {
                    "npc": primary["name"],
                    "role": primary["role"],
                    "stage_direction": gate_eval.stage_direction or "(responde con presteza)",
                    "speech": gate_eval.direct_speech,
                    "engine_used": f"decision_gate ({gate_eval.verdict.lower()})",
                    "latency_ms": gate_eval.latency_ms,
                    "tokens_used": 0,
                    "turn_role": "primary_speaker"
                }
            else:
                primary_needs_llm = True
                if primary_cortex and hasattr(primary_cortex, "assemble_context_briefing"):
                    try:
                        primary_briefing = primary_cortex.assemble_context_briefing(
                            query=message,
                            current_tick=cur_tick,
                            current_valence=primary.get("pad", {}).get("pleasure", 0.0),
                            token_budget=350,
                        )
                    except Exception as exc:
                        logger.warning("Error ensamblando briefing primario para %s: %s", primary["name"], exc)
                if primary_ctx_loc.get("era_tech_context"):
                    primary_briefing = (primary_briefing + "\n\n" + primary_ctx_loc["era_tech_context"]).strip()

    # FASE 2 (SIN lock): Llamada de red a LM Studio / fallback para primary_speaker
    if primary and primary_needs_llm:
        def primary_fallback():
            res = ConversationalArbiter.generate_contextual_response(
                primary, message, primary_ctx_loc, player_name, is_primary=True, domain=domain,
                conversation_history=history_snapshot, primary_name=primary["name"]
            )
            return {
                "npc": primary["name"],
                "role": primary["role"],
                "stage_direction": res["stage_direction"],
                "speech": res["speech"],
                "turn_role": "primary_speaker"
            }

        primary_resp = ws.llm_client.generate_npc_response(
            npc_profile=primary_profile,
            user_message=message,
            context_location=primary_ctx_loc,
            interlocutor_name=player_name,
            interaction_mode="general_room_primary",
            conversation_history=history_snapshot,
            fallback_handler=primary_fallback,
            precomputed_briefing=primary_briefing,
            defer_memory_ops=True,
        )
        primary_resp["turn_role"] = "primary_speaker"

    npc_responses: List[Dict[str, Any]] = []
    secondary_profile: Dict[str, Any] = {}
    secondary_ctx_loc: Dict[str, Any] = {}
    secondary_briefing: str = ""

    # FASE 3 (con lock): Persistir estado del hablante primario y preparar secundario si aplica
    with ws.state_lock:
        if primary and primary_resp is not None:
            npc_primary_live = ws.npcs.get(primary["name"], primary)
            ag_primary = ws.active_agents.get(primary["name"])
            primary_cortex = getattr(ag_primary.memory, "cortex", None) if ag_primary else None
            cur_tick = ws.chronos.tick

            pending_ops = primary_resp.pop("pending_memory_ops", None) or []
            if primary_cortex and pending_ops:
                primary_resp["memory_ops_applied"] = MemoryToolExecutor.execute_operations(
                    primary_cortex, pending_ops, current_tick=cur_tick
                )

            if ag_primary:
                npc_primary_live["pad"] = {
                    "pleasure": round(ag_primary.sheet.emotions.current_pad.pleasure, 2),
                    "arousal": round(ag_primary.sheet.emotions.current_pad.arousal, 2),
                    "dominance": round(ag_primary.sheet.emotions.current_pad.dominance, 2),
                }

            if primary_cortex:
                primary_cortex.record_dialogue(
                    interlocutor=player_name,
                    message_spoken=message,
                    my_reply=primary_resp["speech"],
                    tick=cur_tick,
                    valence=npc_primary_live["pad"]["pleasure"],
                    topic=domain
                )
                if not primary_resp.get("memory_ops_applied"):
                    ops_res = MemoryToolExecutor.extract_and_apply_from_turn(
                        cortex=primary_cortex,
                        interlocutor_name=player_name,
                        user_message=message,
                        current_tick=cur_tick,
                    )
                    if ops_res:
                        primary_resp["memory_ops_applied"] = ops_res
                if ag_primary:
                    tom_check = ag_primary.sheet.tom.assess_statement_veracity(
                        speaker_name=player_name,
                        statement_text=message,
                        epistemic_graph=ag_primary.sheet.knowledge,
                        bi_temporal_store=primary_cortex.bi_temporal,
                    )
                    primary_resp["tom_veracity"] = tom_check["verdict"]
                    deed_hit = SocialReputationEngine.detect_deed_in_dialogue(message)
                    if deed_hit:
                        deed_res = SocialReputationEngine.record_player_deed(
                            agent_obj=ag_primary,
                            interlocutor_name=player_name,
                            deed_type=deed_hit[0],
                            description=deed_hit[1],
                            current_tick=cur_tick,
                        )
                        primary_resp["reputation_update"] = deed_res.get("policy")
            npc_responses.append(primary_resp)

        if secondary:
            era_tech_s = _era_world_service.build_era_and_tech_briefing(ws, secondary["name"], query=message)
            era_cur_s = getattr(getattr(ws, "era_package", None), "currency", None)
            secondary_ctx_loc = {
                **loc_snapshot,
                "tick": ws.chronos.tick,
                "atmosphere": ws.chronos.get_atmospheric_state(loc_region),
                "era_tech_context": era_tech_s["briefing_text"],
                "known_technologies": era_tech_s["known_technologies"],
                "monuments": era_tech_s.get("monuments", []),
                "family_narratives": era_tech_s.get("family_narratives", []),
                "recent_history_notes": era_tech_s.get("recent_history_notes", []),
                "era_id": getattr(getattr(ws, "era_package", None), "era_id", "aethelgard_medieval"),
                "era_name": era_tech_s["era_name"],
                "year_str": era_tech_s["year_str"],
                "currency_name": era_cur_s.name if era_cur_s else "Monedas de Plata",
                "currency_symbol": era_cur_s.symbol if era_cur_s else "MP",
            }
            if not primary_resolved_by_gate:
                ag_sec = ws.get_or_create_full_agent(secondary["name"])
                sec_cortex = getattr(ag_sec.memory, "cortex", None) if ag_sec else None
                secondary_profile = {**secondary, "cortex": sec_cortex, "psyche": ag_sec.sheet.psyche if ag_sec else None}
                if sec_cortex and hasattr(sec_cortex, "assemble_context_briefing"):
                    try:
                        secondary_briefing = sec_cortex.assemble_context_briefing(
                            query=message,
                            current_tick=ws.chronos.tick,
                            current_valence=secondary.get("pad", {}).get("pleasure", 0.0),
                            token_budget=140,
                        )
                    except Exception as exc:
                        logger.warning("Error ensamblando briefing secundario para %s: %s", secondary["name"], exc)
                if secondary_ctx_loc.get("era_tech_context"):
                    secondary_briefing = (secondary_briefing + "\n\n" + secondary_ctx_loc["era_tech_context"]).strip()

    # FASE 4 (SIN lock): Inferencia secundaria sin bloquear el servidor
    secondary_resp: Optional[Dict[str, Any]] = None
    if secondary:
        def secondary_fallback():
            res = ConversationalArbiter.generate_contextual_response(
                secondary, message, secondary_ctx_loc, player_name, is_primary=False, domain=domain,
                conversation_history=history_snapshot, primary_name=primary["name"] if primary else None
            )
            return {
                "npc": secondary["name"],
                "role": secondary["role"],
                "stage_direction": res["stage_direction"],
                "speech": res["speech"],
                "turn_role": "secondary_speaker"
            }

        if primary_resolved_by_gate:
            # Preservar el presupuesto 0-token / <5 ms cuando FastDecisionGate ya resolvió al hablante primario
            t_sec0 = time.perf_counter()
            if primary_gate_verdict in ("BLOCK_ETHICAL_VIOLATION", "BLOCK_COMMERCIAL_DISTRUST"):
                p_name = primary["name"] if primary else "la casa"
                secondary_resp = {
                    "npc": secondary["name"],
                    "role": secondary["role"],
                    "stage_direction": f"(cruza los brazos y respalda con mirada severa la decisión de {p_name})",
                    "speech": f"Has oído bien a {p_name}, {player_name}. Aquí nos cuidamos entre vecinos.",
                    "turn_role": "secondary_speaker",
                }
            else:
                secondary_resp = secondary_fallback()
            secondary_resp["engine_used"] = "decision_gate_secondary_bypass"
            secondary_resp["tokens_used"] = 0
            secondary_resp["latency_ms"] = round((time.perf_counter() - t_sec0) * 1000.0, 2)
        else:
            if ws.llm_client.enable_local_llm and getattr(ws.llm_client, "_server_online", False):
                time.sleep(0.05)  # Breve respiro sin lock para que LM Studio libere el slot

            secondary_resp = ws.llm_client.generate_npc_response(
                npc_profile=secondary_profile,
                user_message=message,
                context_location=secondary_ctx_loc,
                interlocutor_name=player_name,
                interaction_mode="general_room_secondary",
                conversation_history=history_snapshot,
                fallback_handler=secondary_fallback,
                precomputed_briefing=secondary_briefing,
                defer_memory_ops=True,
            )
            secondary_resp["turn_role"] = "secondary_speaker"

    # FASE 5 (con lock): Persistir secundario y actualizar historial de sala
    with ws.state_lock:
        if secondary and secondary_resp is not None:
            ag_sec = ws.active_agents.get(secondary["name"])
            sec_cortex = getattr(ag_sec.memory, "cortex", None) if ag_sec else None
            pending_sec_ops = secondary_resp.pop("pending_memory_ops", None) or []
            if sec_cortex and pending_sec_ops:
                secondary_resp["memory_ops_applied"] = MemoryToolExecutor.execute_operations(
                    sec_cortex, pending_sec_ops, current_tick=ws.chronos.tick
                )
            if sec_cortex:
                sec_cortex.record_dialogue(
                    interlocutor=player_name,
                    message_spoken=message,
                    my_reply=secondary_resp["speech"],
                    tick=ws.chronos.tick,
                    topic=domain
                )
            npc_responses.append(secondary_resp)

        history = list(ws.location_dialogue_history.get(location_id, []))
        history.append({
            "speaker": player_name,
            "text": message,
            "is_user": True,
            "location": location_id,
            "domain": domain
        })
        if primary and primary_resp is not None:
            history.append({
                "speaker": primary["name"],
                "text": primary_resp["speech"],
                "stage_direction": primary_resp["stage_direction"],
                "is_user": False,
                "location": location_id,
                "domain": domain,
                "is_primary": True
            })
        if secondary and secondary_resp is not None:
            history.append({
                "speaker": secondary["name"],
                "text": secondary_resp["speech"],
                "stage_direction": secondary_resp["stage_direction"],
                "is_user": False,
                "location": location_id,
                "domain": domain,
                "is_primary": False
            })

        if len(history) > 10:
            history = history[-10:]
        ws.location_dialogue_history[location_id] = history
        hist_len = len(history)

    return {
        "location_name": loc_name,
        "speaker": player_name,
        "mode": "general_room_chat",
        "message": message,
        "domain": domain,
        "audience_size": audience_size,
        "primary_speaker": primary["name"] if primary else None,
        "secondary_speaker": secondary["name"] if secondary else None,
        "npc_responses": npc_responses,
        "ambient_reactions": ambient,
        "dialogue_history_turns": hist_len
    }


def whisper_direct_npc_chat(ws, npc_name: str, player_name: str, message: str) -> Dict[str, Any]:
    """
    Chat Directo / Susurro con Inferencia Dual (LM Bionic Gemma + ToM + Fallback).
    Ejecuta la llamada HTTP a LM Studio fuera de `ws.state_lock` para no bloquear
    peticiones de lectura concurrentes del servidor web.
    """
    # FASE 1 (con lock): Resolver NPC, hidratar agente, evaluar FastDecisionGate y precomputar briefing
    with ws.state_lock:
        target_match = None
        target_low = npc_name.strip().lower()
        for n in ws.npcs:
            if n.lower() == target_low:
                target_match = n
                break
        real_name = target_match if target_match else npc_name.strip()
        npc_live = ws.npcs.get(real_name)
        if not npc_live:
            return {"error": f"NPC '{npc_name}' no encontrado."}
        npc_snap = dict(npc_live)

        loc = ws.locations.get(npc_snap["current_location"], LocationSpace("valle", "El Valle", "valle", "public"))
        loc_snap = asdict(loc)
        w_key = f"{player_name}_{real_name}"
        w_hist_snap = list(ws.whisper_dialogue_history.get(w_key, []))

        ag_w = ws.get_or_create_full_agent(real_name)
        w_cortex = getattr(ag_w.memory, "cortex", None) if ag_w else None
        w_profile = {**npc_snap, "cortex": w_cortex, "psyche": ag_w.sheet.psyche if ag_w else None}
        cur_tick = ws.chronos.tick
        era_tech_w = _era_world_service.build_era_and_tech_briefing(ws, real_name, query=message)
        era_cur_w = getattr(getattr(ws, "era_package", None), "currency", None)
        ctx_loc_snap = {
            **loc_snap,
            "tick": cur_tick,
            "atmosphere": ws.chronos.get_atmospheric_state(loc.region),
            "era_tech_context": era_tech_w["briefing_text"],
            "known_technologies": era_tech_w["known_technologies"],
            "monuments": era_tech_w.get("monuments", []),
            "family_narratives": era_tech_w.get("family_narratives", []),
            "recent_history_notes": era_tech_w.get("recent_history_notes", []),
            "era_id": getattr(getattr(ws, "era_package", None), "era_id", "aethelgard_medieval"),
            "era_name": era_tech_w["era_name"],
            "year_str": era_tech_w["year_str"],
            "currency_name": era_cur_w.name if era_cur_w else "Monedas de Plata",
            "currency_symbol": era_cur_w.symbol if era_cur_w else "MP",
        }
        w_gate = FastDecisionGate.evaluate_request(
            npc_profile=w_profile,
            user_message=message,
            location_context={
                **loc_snap,
                "tick": cur_tick,
                "player_name": player_name,
                "world_name": era_tech_w.get("era_name", "Aethelgard"),
                "currency_name": era_cur_w.name if era_cur_w else "Monedas de Plata",
                "currency_symbol": era_cur_w.symbol if era_cur_w else "MP",
            },
            cortex=w_cortex,
            conversation_history=w_hist_snap,
            agent_obj=ag_w
        )

        resp: Optional[Dict[str, Any]] = None
        needs_llm = False
        w_briefing = ""
        if w_gate.verdict != "ESCALATE_TO_SYSTEM2" and w_gate.direct_speech:
            resp = {
                "npc": npc_snap["name"],
                "role": npc_snap["role"],
                "stage_direction": w_gate.stage_direction or "(responde en privado)",
                "speech": w_gate.direct_speech,
                "engine_used": f"decision_gate ({w_gate.verdict.lower()})",
                "latency_ms": w_gate.latency_ms,
                "tokens_used": 0
            }
        else:
            needs_llm = True
            if w_cortex and hasattr(w_cortex, "assemble_context_briefing"):
                try:
                    w_briefing = w_cortex.assemble_context_briefing(
                        query=message,
                        current_tick=cur_tick,
                        current_valence=npc_snap.get("pad", {}).get("pleasure", 0.0),
                        token_budget=350,
                    )
                except Exception as exc:
                    logger.warning("Error ensamblando briefing de susurro para %s: %s", real_name, exc)
            if ctx_loc_snap.get("era_tech_context"):
                w_briefing = (w_briefing + "\n\n" + ctx_loc_snap["era_tech_context"]).strip()

    # FASE 2 (SIN lock): Inferencia LLM local / fallback heurístico
    if needs_llm:
        def fallback_direct_builder():
            ctx_res = ConversationalArbiter.generate_contextual_response(
                npc=npc_snap,
                user_message=message,
                location=ctx_loc_snap,
                player_name=player_name,
                is_primary=True,
                domain="whisper_direct",
                conversation_history=w_hist_snap
            )
            return {
                "npc": npc_snap["name"],
                "role": npc_snap["role"],
                "stage_direction": ctx_res["stage_direction"],
                "speech": ctx_res["speech"]
            }

        resp = ws.llm_client.generate_npc_response(
            npc_profile=w_profile,
            user_message=message,
            context_location=ctx_loc_snap,
            interlocutor_name=player_name,
            interaction_mode="direct_whisper",
            conversation_history=w_hist_snap,
            fallback_handler=fallback_direct_builder,
            precomputed_briefing=w_briefing,
            defer_memory_ops=True,
        )

    assert resp is not None

    # FASE 3 (con lock): Persistir PAD, diálogo, memory_ops, ToM, reputación e historial
    with ws.state_lock:
        npc = ws.npcs.get(real_name, npc_snap)
        ag_w = ws.active_agents.get(real_name)
        w_cortex = getattr(ag_w.memory, "cortex", None) if ag_w else None
        cur_tick = ws.chronos.tick

        if ag_w:
            npc["pad"] = {
                "pleasure": round(ag_w.sheet.emotions.current_pad.pleasure, 2),
                "arousal": round(ag_w.sheet.emotions.current_pad.arousal, 2),
                "dominance": round(ag_w.sheet.emotions.current_pad.dominance, 2),
            }

        tom_veracity = "neutral_claim"
        pending_ops = resp.pop("pending_memory_ops", None) or []
        applied_ops = list(resp.get("memory_ops_applied") or [])
        if w_cortex:
            if pending_ops:
                applied_ops.extend(
                    MemoryToolExecutor.execute_operations(w_cortex, pending_ops, current_tick=cur_tick)
                )
            w_cortex.record_dialogue(
                interlocutor=player_name,
                message_spoken=message,
                my_reply=resp["speech"],
                tick=cur_tick,
                valence=npc["pad"]["pleasure"],
                topic="whisper_direct"
            )
            if not applied_ops:
                applied_ops = MemoryToolExecutor.extract_and_apply_from_turn(
                    cortex=w_cortex,
                    interlocutor_name=player_name,
                    user_message=message,
                    current_tick=cur_tick,
                )
            if ag_w:
                tom_check = ag_w.sheet.tom.assess_statement_veracity(
                    speaker_name=player_name,
                    statement_text=message,
                    epistemic_graph=ag_w.sheet.knowledge,
                    bi_temporal_store=w_cortex.bi_temporal,
                )
                tom_veracity = tom_check["verdict"]
                deed_hit = SocialReputationEngine.detect_deed_in_dialogue(message)
                if deed_hit:
                    SocialReputationEngine.record_player_deed(
                        agent_obj=ag_w,
                        interlocutor_name=player_name,
                        deed_type=deed_hit[0],
                        description=deed_hit[1],
                        current_tick=cur_tick,
                    )

        w_hist = list(ws.whisper_dialogue_history.get(w_key, []))
        w_hist.append({"speaker": player_name, "text": message, "is_user": True})
        w_hist.append({"speaker": real_name, "text": resp["speech"], "stage_direction": resp["stage_direction"], "is_user": False})
        if len(w_hist) > 10:
            w_hist = w_hist[-10:]
        ws.whisper_dialogue_history[w_key] = w_hist
        pad_out = dict(npc["pad"])

    return {
        "mode": "direct_whisper",
        "interlocutor": resp["npc"],
        "role": resp["role"],
        "emotional_state": pad_out,
        "stage_direction": resp["stage_direction"],
        "speech": resp["speech"],
        "engine_used": resp.get("engine_used", "hybrid_engine"),
        "memory_ops_applied": applied_ops,
        "tom_veracity": tom_veracity,
        "tom_attention": "Foco de atención individual activo; confidencialidad respetada."
    }
