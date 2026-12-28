"""
Tests de integración para endpoints REST `/api/v2/*` (`core/api_routes.py`)
y comandos CLI v2 (`/era`, `/chronicle`, `/science`, `/timeskip`, `/rules`).
"""
from types import SimpleNamespace

from core.world_server import WorldServer
from core.resource_market import CityResourceMarket
from core.api_routes import APIContext, GET_V2_LOCKED_ROUTES, POST_V2_LOCKED_ROUTES
from core.cli_commands import CLI_COMMAND_HANDLERS


def _make_ctx():
    ws = WorldServer(enable_local_llm=False)
    market = CityResourceMarket()
    ws.city_market = market
    return APIContext(
        world_server=ws,
        city_market=market,
        multiplayer_engine=None,
        resolve_safe_path=lambda p, exts: p,
    )


def test_v2_rest_get_and_post_routes():
    ctx = _make_ctx()

    # 1. GET /api/v2/era
    era_payload, status = GET_V2_LOCKED_ROUTES["/api/v2/era"](ctx, {})
    assert status == 200
    assert era_payload["era_id"] == "aethelgard_medieval"
    assert era_payload["engine_version"] == "2.0.0"

    # 2. POST /api/v2/science/investigate & /api/v2/science/invent
    inv_payload, status = POST_V2_LOCKED_ROUTES["/api/v2/science/investigate"](
        ctx, {"observation": "Palanca hidráulica reduce esfuerzo.", "question": "¿Cuánta carga soporta?"}
    )
    assert status == 200 and inv_payload["success"] is True

    invent_ok, status = POST_V2_LOCKED_ROUTES["/api/v2/science/invent"](
        ctx,
        {
            "name": "Prensa Hidráulica API",
            "components": [
                {"component_id": "r", "mechanism_id": "rueda_hidraulica", "material_id": "madera_roble", "quantity": 1},
                {"component_id": "p", "mechanism_id": "prensa_palanca", "material_id": "hierro", "quantity": 1},
            ],
            "connections": [{"from_comp": "r", "from_port": "mechanical", "to_comp": "p", "to_port": "mechanical"}],
            "energy_source_id": "corriente_fluvial",
            "operating_temp_c": 40.0,
        },
    )
    assert status == 200 and invent_ok["success"] is True

    # Invención imposible vía API debe devolver 400
    invent_bad, status = POST_V2_LOCKED_ROUTES["/api/v2/science/invent"](
        ctx,
        {
            "name": "Móvil Perpetuo API",
            "components": [{"component_id": "r", "mechanism_id": "rueda_hidraulica", "material_id": "madera_roble", "quantity": 1}],
            "connections": [],
            "energy_source_id": "corriente_fluvial",
            "claimed_efficiency": 1.5,
        },
    )
    assert status == 400 and invent_bad["success"] is False

    # 3. POST /api/v2/multiscale/advance & GET /api/v2/multiscale
    adv_payload, status = POST_V2_LOCKED_ROUTES["/api/v2/multiscale/advance"](
        ctx, {"steps": 1, "scale": "decade", "seed": 11}
    )
    assert status == 200 and adv_payload["success"] is True
    assert adv_payload["interval"]["executed_years"] == 10.0

    ms_payload, status = GET_V2_LOCKED_ROUTES["/api/v2/multiscale"](ctx, {"target_era": ["contemporary_2026"]})
    assert status == 200
    assert ms_payload["total_compressed_years"] == 10.0
    assert "era_transition_readiness" in ms_payload

    # 4. POST /api/v2/era/switch (societal_choice=debate conserva época actual)
    sw_debate, status = POST_V2_LOCKED_ROUTES["/api/v2/era/switch"](
        ctx, {"target_era_id": "contemporary_2026", "societal_choice": "debate", "reason": "consulta_ciudadana"}
    )
    assert status == 200 and sw_debate["transitioned"] is False

    # 5. GET /api/v2/history, /api/v2/chronicle, /api/v2/continuity, /api/v2/science, /api/v2/rules
    hist_p, s1 = GET_V2_LOCKED_ROUTES["/api/v2/history"](ctx, {"limit": ["50"]})
    chr_p, s2 = GET_V2_LOCKED_ROUTES["/api/v2/chronicle"](ctx, {"level": ["technological"]})
    cnt_p, s3 = GET_V2_LOCKED_ROUTES["/api/v2/continuity"](ctx, {})
    sci_p, s4 = GET_V2_LOCKED_ROUTES["/api/v2/science"](ctx, {})
    rul_p, s5 = GET_V2_LOCKED_ROUTES["/api/v2/rules"](ctx, {})
    assert (s1, s2, s3, s4, s5) == (200, 200, 200, 200, 200)
    assert hist_p["events_count"] >= 2
    assert chr_p["grounded_only_in_recorded_facts"] is True
    assert cnt_p["institutions_count"] >= 1
    assert sci_p["metrics"]["novelty_emergent_technologies"] >= 1
    assert rul_p["model_version"] == "1.0.0"

    # 6. POST /api/v2/rules/propose sin justificación científica es rechazado con 400
    r_bad, status = POST_V2_LOCKED_ROUTES["/api/v2/rules/propose"](
        ctx, {"name": "Sin Anomalía", "domain": "material_blend", "condition": {}, "effect": {"add_hardness": 1.0}}
    )
    assert status == 400 and r_bad["success"] is False


def test_v2_cli_commands_execute_cleanly(capsys):
    ws = WorldServer(enable_local_llm=False)
    cli = SimpleNamespace(world_server=ws, city_market=CityResourceMarket(), current_tick=0)

    assert CLI_COMMAND_HANDLERS["/era"](cli, "") is True
    assert CLI_COMMAND_HANDLERS["/era"](cli, "readiness contemporary_2026") is True
    assert CLI_COMMAND_HANDLERS["/timeskip"](cli, "5 year") is True
    assert CLI_COMMAND_HANDLERS["/chronicle"](cli, "global") is True
    assert CLI_COMMAND_HANDLERS["/science"](cli, "") is True
    assert CLI_COMMAND_HANDLERS["/rules"](cli, "") is True

    out = capsys.readouterr().out
    assert "Motor Multiépoca" in out
    assert "Preparación No Determinista" in out
    assert "Crónica del Historiador" in out
    assert "Motor Científico" in out
    assert "Extensiones de Reglas Físicas" in out
