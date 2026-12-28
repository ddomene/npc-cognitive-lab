"""
Módulo de Persistencia SQLite y Exportación Científica JSON (memory/persistence.py).
Guarda y restaura de forma atómica el estado completo de Aethelgard:
- Reloj circadiano, microclimas por bioma, solares edificables y mercado de recursos.
- Ubicaciones, ocupantes y vectores PAD de los 205 NPCs.
- Agentes instanciados (DualSystemNPC) y las 6 capas de su VanguardCognitiveCortex:
  CoreMemoryBlocks, CognitiveMemoryItem, BiTemporalMemoryStore, EntityRelations,
  SkillLibrary y documentos archivísticos.
"""
import json
import os
import sqlite3
import time
from contextlib import contextmanager
from dataclasses import asdict
from typing import Dict, Any, Optional, List, Iterator

from memory.bi_temporal import TemporalFact
from memory.cognitive_cortex import CognitiveMemoryItem, EntityRelation
from memory.core_memory import CoreMemoryBlock
from memory.skill_library import ExecutableSkill, SkillStep
from core.resource_market import MarketCommodity
from core.spatial_affordances import PhysicalItem
from core.social_institutions import SocialContract, MoralDebtEntry
from core.theory_of_mind import MentalModelOfOther
from core.era_engine import (
    ENGINE_VERSION,
    SCHEMA_VERSION,
    EraPackage,
    Scenario,
    EraRegistry,
    MigrationRecord,
    build_locations_and_plots_from_scenario,
)
from core.world_catalog import LocationSpace, BuildablePlot, get_all_locations, get_all_plots, get_all_npcs
from core.spatial_topology import SpatialTopologyNetwork


def _extract_trailing_int(identifier: str) -> int:
    """Extrae el sufijo numérico final de un ID (`mem_..._0012` -> 12) para restaurar contadores sin colisiones."""
    tail = str(identifier or "").rsplit("_", 1)[-1]
    return int(tail) if tail.isdigit() else 0


def apply_schema_migrations(ws_rows: Dict[str, Any]) -> List[str]:
    """
    Pipeline explícito de migraciones de esquema SQLite (v1 -> v2 -> v2.1) sin alterar historia (PFC §8.1).
    Normaliza campos añadidos en versiones posteriores (p. ej. `family_name`, `archived_events`).
    """
    applied: List[str] = []
    em = ws_rows.get("engine_metadata")
    if not isinstance(em, dict):
        return applied
    sv = int(em.get("schema_version", 1))
    if sv < SCHEMA_VERSION:
        applied.append(f"schema_upgrade_v{sv}_to_v{SCHEMA_VERSION}")
        em["schema_version"] = SCHEMA_VERSION
    # Normalizar `family_name` en censos previos (Fix B4 retroactivo)
    census = ws_rows.get("npc_census")
    if isinstance(census, dict):
        patched = 0
        for npc in census.values():
            if isinstance(npc, dict) and not npc.get("family_name") and npc.get("family"):
                npc["family_name"] = npc["family"]
                patched += 1
        if patched:
            applied.append(f"normalized_family_name:{patched}")
    return applied


DEFAULT_DB_PATH = os.path.join(
    os.path.dirname(os.path.dirname(os.path.abspath(__file__))),
    "data",
    "aethelgard.db"
)


class SQLiteStateStore:
    """Almacén transaccional SQLite para persistencia multi-sesión de Aethelgard."""

    def __init__(self, db_path: str = DEFAULT_DB_PATH):
        self.db_path = db_path
        parent = os.path.dirname(os.path.abspath(db_path))
        if parent:
            os.makedirs(parent, exist_ok=True)
        self._init_schema()

    @contextmanager
    def _connect(self) -> Iterator[sqlite3.Connection]:
        conn = sqlite3.connect(self.db_path)
        conn.row_factory = sqlite3.Row
        try:
            conn.execute("PRAGMA journal_mode=WAL;")
            conn.execute("PRAGMA foreign_keys=ON;")
            yield conn
            conn.commit()
        except Exception:
            conn.rollback()
            raise
        finally:
            conn.close()

    def _init_schema(self):
        with self._connect() as conn:
            conn.executescript(
                """
                CREATE TABLE IF NOT EXISTS world_state (
                    key TEXT PRIMARY KEY,
                    value_json TEXT NOT NULL,
                    updated_at REAL NOT NULL
                );

                CREATE TABLE IF NOT EXISTS agents (
                    name TEXT PRIMARY KEY,
                    role TEXT NOT NULL,
                    current_goal TEXT NOT NULL,
                    autonomy_unlocked INTEGER NOT NULL,
                    internal_tick INTEGER NOT NULL,
                    pad_json TEXT NOT NULL,
                    baseline_pad_json TEXT NOT NULL,
                    active_emotion TEXT NOT NULL,
                    drives_json TEXT NOT NULL,
                    silver_coins REAL NOT NULL,
                    beliefs_json TEXT NOT NULL,
                    updated_at REAL NOT NULL
                );

                CREATE TABLE IF NOT EXISTS core_memory_blocks (
                    agent_name TEXT NOT NULL,
                    label TEXT NOT NULL,
                    description TEXT NOT NULL,
                    value TEXT NOT NULL,
                    char_limit INTEGER NOT NULL,
                    read_only INTEGER NOT NULL,
                    PRIMARY KEY (agent_name, label),
                    FOREIGN KEY (agent_name) REFERENCES agents(name) ON DELETE CASCADE
                );

                CREATE TABLE IF NOT EXISTS cortex_memories (
                    id TEXT NOT NULL,
                    agent_name TEXT NOT NULL,
                    modality TEXT NOT NULL,
                    content TEXT NOT NULL,
                    tick INTEGER NOT NULL,
                    timestamp REAL NOT NULL,
                    importance REAL NOT NULL,
                    emotional_valence REAL NOT NULL,
                    confidence REAL NOT NULL,
                    provenance_type TEXT NOT NULL,
                    source_agent TEXT NOT NULL,
                    entities_json TEXT NOT NULL,
                    keywords_json TEXT NOT NULL,
                    metadata_json TEXT NOT NULL,
                    is_active INTEGER NOT NULL,
                    embedding_json TEXT,
                    PRIMARY KEY (agent_name, id),
                    FOREIGN KEY (agent_name) REFERENCES agents(name) ON DELETE CASCADE
                );

                CREATE TABLE IF NOT EXISTS bitemporal_facts (
                    id TEXT NOT NULL,
                    agent_name TEXT NOT NULL,
                    subject TEXT NOT NULL,
                    predicate TEXT NOT NULL,
                    object_value TEXT NOT NULL,
                    confidence REAL NOT NULL,
                    event_tick INTEGER NOT NULL,
                    asserted_tick INTEGER NOT NULL,
                    valid_until_tick INTEGER,
                    superseded_by_id TEXT,
                    is_current INTEGER NOT NULL,
                    source_type TEXT NOT NULL,
                    source_agent TEXT NOT NULL,
                    tags_json TEXT NOT NULL,
                    PRIMARY KEY (agent_name, id),
                    FOREIGN KEY (agent_name) REFERENCES agents(name) ON DELETE CASCADE
                );

                CREATE TABLE IF NOT EXISTS entity_relations (
                    agent_name TEXT NOT NULL,
                    source_entity TEXT NOT NULL,
                    target_entity TEXT NOT NULL,
                    relation_type TEXT NOT NULL,
                    weight REAL NOT NULL,
                    sentiment REAL NOT NULL,
                    established_tick INTEGER NOT NULL,
                    notes TEXT NOT NULL,
                    PRIMARY KEY (agent_name, source_entity, target_entity, relation_type),
                    FOREIGN KEY (agent_name) REFERENCES agents(name) ON DELETE CASCADE
                );

                CREATE TABLE IF NOT EXISTS procedural_skills (
                    agent_name TEXT NOT NULL,
                    skill_id TEXT NOT NULL,
                    skill_json TEXT NOT NULL,
                    PRIMARY KEY (agent_name, skill_id),
                    FOREIGN KEY (agent_name) REFERENCES agents(name) ON DELETE CASCADE
                );

                CREATE TABLE IF NOT EXISTS archival_documents (
                    agent_name TEXT NOT NULL,
                    doc_id TEXT NOT NULL,
                    doc_json TEXT NOT NULL,
                    PRIMARY KEY (agent_name, doc_id),
                    FOREIGN KEY (agent_name) REFERENCES agents(name) ON DELETE CASCADE
                );
                """
            )
            # Migración automática no destructiva si una BD previa no tiene embedding_json, tom_models_json o PK compuesta (C2)
            cm_info = list(conn.execute("PRAGMA table_info(cortex_memories);"))
            cols = {row["name"] for row in cm_info}
            if "embedding_json" not in cols:
                conn.execute("ALTER TABLE cortex_memories ADD COLUMN embedding_json TEXT;")
            if sum(1 for row in cm_info if row["pk"] > 0) < 2:
                conn.executescript(
                    """
                    ALTER TABLE cortex_memories RENAME TO cortex_memories_legacy_pk;
                    CREATE TABLE cortex_memories (
                        id TEXT NOT NULL, agent_name TEXT NOT NULL, modality TEXT NOT NULL,
                        content TEXT NOT NULL, tick INTEGER NOT NULL, timestamp REAL NOT NULL,
                        importance REAL NOT NULL, emotional_valence REAL NOT NULL, confidence REAL NOT NULL,
                        provenance_type TEXT NOT NULL, source_agent TEXT NOT NULL, entities_json TEXT NOT NULL,
                        keywords_json TEXT NOT NULL, metadata_json TEXT NOT NULL, is_active INTEGER NOT NULL,
                        embedding_json TEXT,
                        PRIMARY KEY (agent_name, id),
                        FOREIGN KEY (agent_name) REFERENCES agents(name) ON DELETE CASCADE
                    );
                    INSERT OR IGNORE INTO cortex_memories (
                        id, agent_name, modality, content, tick, timestamp, importance,
                        emotional_valence, confidence, provenance_type, source_agent,
                        entities_json, keywords_json, metadata_json, is_active, embedding_json
                    ) SELECT
                        id, agent_name, modality, content, tick, timestamp, importance,
                        emotional_valence, confidence, provenance_type, source_agent,
                        entities_json, keywords_json, metadata_json, is_active, embedding_json
                    FROM cortex_memories_legacy_pk;
                    DROP TABLE cortex_memories_legacy_pk;
                    """
                )
            bf_info = list(conn.execute("PRAGMA table_info(bitemporal_facts);"))
            if sum(1 for row in bf_info if row["pk"] > 0) < 2:
                conn.executescript(
                    """
                    ALTER TABLE bitemporal_facts RENAME TO bitemporal_facts_legacy_pk;
                    CREATE TABLE bitemporal_facts (
                        id TEXT NOT NULL, agent_name TEXT NOT NULL, subject TEXT NOT NULL,
                        predicate TEXT NOT NULL, object_value TEXT NOT NULL, confidence REAL NOT NULL,
                        event_tick INTEGER NOT NULL, asserted_tick INTEGER NOT NULL, valid_until_tick INTEGER,
                        superseded_by_id TEXT, is_current INTEGER NOT NULL, source_type TEXT NOT NULL,
                        source_agent TEXT NOT NULL, tags_json TEXT NOT NULL,
                        PRIMARY KEY (agent_name, id),
                        FOREIGN KEY (agent_name) REFERENCES agents(name) ON DELETE CASCADE
                    );
                    INSERT OR IGNORE INTO bitemporal_facts (
                        id, agent_name, subject, predicate, object_value, confidence,
                        event_tick, asserted_tick, valid_until_tick, superseded_by_id,
                        is_current, source_type, source_agent, tags_json
                    ) SELECT
                        id, agent_name, subject, predicate, object_value, confidence,
                        event_tick, asserted_tick, valid_until_tick, superseded_by_id,
                        is_current, source_type, source_agent, tags_json
                    FROM bitemporal_facts_legacy_pk;
                    DROP TABLE bitemporal_facts_legacy_pk;
                    """
                )
            acols = {row["name"] for row in conn.execute("PRAGMA table_info(agents);")}
            if "tom_models_json" not in acols:
                conn.execute("ALTER TABLE agents ADD COLUMN tom_models_json TEXT;")
            if "inventory_json" not in acols:
                conn.execute("ALTER TABLE agents ADD COLUMN inventory_json TEXT;")

    def save_world(self, world_server, city_market: Optional[Any] = None) -> Dict[str, Any]:
        """Guarda atómicamente el estado del mundo y de todos los agentes instanciados en SQLite."""
        now = time.time()
        if city_market is None and getattr(world_server, "city_market", None) is not None:
            city_market = world_server.city_market
        counts = {
            "agents_saved": 0,
            "memories_saved": 0,
            "facts_saved": 0,
            "skills_saved": 0,
            "relations_saved": 0,
            "archival_docs_saved": 0,
        }

        with self._connect() as conn:
            # 1. Metadatos del mundo (engine_version, era_package, scenario, migraciones, chronos, plots, NPCs)
            world_blobs = {
                "engine_metadata": {
                    "engine_version": getattr(world_server, "engine_version", ENGINE_VERSION),
                    "schema_version": getattr(world_server, "schema_version", SCHEMA_VERSION),
                    "era_id": getattr(getattr(world_server, "era_package", None), "era_id", "aethelgard_medieval"),
                    "scenario_id": getattr(getattr(world_server, "scenario", None), "scenario_id", "aethelgard_oakhaven_1200"),
                    "start_year": getattr(world_server.chronos, "start_year", 1200),
                    "year_suffix": getattr(world_server.chronos, "year_suffix", "d. C."),
                    "era_package": world_server.era_package.to_dict() if hasattr(world_server, "era_package") else None,
                    "scenario": world_server.scenario.to_dict() if hasattr(world_server, "scenario") and hasattr(world_server.scenario, "to_dict") else None,
                    "migrations": [m.to_dict() for m in getattr(world_server, "migrations", [])],
                    "era_coexistence": getattr(world_server, "era_coexistence", None),
                    "world_seed": getattr(world_server, "world_seed", None),
                },
                "chronos": {
                    "tick": world_server.chronos.tick,
                    "start_year": getattr(world_server.chronos, "start_year", 1200),
                    "year_suffix": getattr(world_server.chronos, "year_suffix", "d. C."),
                    "ticks_per_day": getattr(world_server.chronos, "ticks_per_day", 96),
                    "days_per_year": getattr(world_server.chronos, "days_per_year", 365),
                    "biome_weathers": world_server.chronos.biome_weathers,
                    "biome_durations": world_server.chronos.biome_durations,
                },
                "topology_state": {
                    "hub_biome_id": getattr(getattr(world_server, "topology", None), "hub_biome_id", None),
                    "biomes": {
                        bid: asdict(bnode)
                        for bid, bnode in getattr(getattr(world_server, "topology", None), "biomes", {}).items()
                    },
                    "passes": [
                        asdict(p) for p in getattr(getattr(world_server, "topology", None), "passes", [])
                    ],
                },
                "locations_catalog": {
                    lid: asdict(loc) for lid, loc in world_server.locations.items()
                },
                "buildable_plots": {
                    pid: asdict(plot) for pid, plot in world_server.buildable_plots.items()
                },
                "npc_runtime": {
                    name: {
                        "current_location": npc.get("current_location"),
                        "residence_id": npc.get("residence_id"),
                        "age": npc.get("age"),
                        "life_stage": npc.get("life_stage"),
                        "role": npc.get("role"),
                        "pad": npc.get("pad", {}),
                    }
                    for name, npc in world_server.npcs.items()
                },
                "npc_census": {
                    name: dict(npc) for name, npc in world_server.npcs.items()
                },
                "location_dialogue_history": world_server.location_dialogue_history,
                "whisper_dialogue_history": world_server.whisper_dialogue_history,
                "autonomous_events_log": world_server.simulation.autonomous_events_log[-150:],
            }
            if hasattr(world_server, "governance"):
                world_blobs["governance_state"] = world_server.governance.to_dict()
            if hasattr(world_server, "agency_toolbox"):
                world_blobs["agency_toolbox_state"] = world_server.agency_toolbox.to_dict()
            if hasattr(world_server, "kinship"):
                world_blobs["kinship_state"] = world_server.kinship.to_dict()
            if hasattr(world_server, "social_bonds"):
                world_blobs["social_bonds_state"] = world_server.social_bonds.to_dict()
            if hasattr(world_server, "secrets_drama"):
                world_blobs["secrets_drama_state"] = world_server.secrets_drama.to_dict()
            if hasattr(world_server, "health_justice"):
                world_blobs["health_justice_state"] = world_server.health_justice.to_dict()
            if hasattr(world_server, "world_history"):
                world_blobs["world_history_state"] = world_server.world_history.to_dict()
            if hasattr(world_server, "continuity"):
                world_blobs["continuity_state"] = world_server.continuity.to_dict()
            if hasattr(world_server, "science"):
                world_blobs["science_state"] = world_server.science.to_dict()
            if hasattr(world_server, "multiscale"):
                world_blobs["multiscale_state"] = world_server.multiscale.to_dict()
            if hasattr(world_server, "rule_extensions"):
                world_blobs["rule_extensions_state"] = world_server.rule_extensions.to_dict()
            if hasattr(world_server, "multi_society"):
                world_blobs["multi_society_state"] = world_server.multi_society.to_dict()
            if hasattr(world_server, "simulation") and hasattr(world_server.simulation, "science_driver"):
                world_blobs["science_driver_state"] = world_server.simulation.science_driver.to_dict()
            # Persistir contratos bilaterales y libros morales de agentes hidratados (Fase 6)
            inst_map = {}
            for aname, ag in world_server.active_agents.items():
                inst = getattr(ag.sheet, "institutions", None)
                if inst:
                    inst_map[aname] = {
                        "factions": list(inst.factions),
                        "active_contracts": [asdict(c) for c in inst.active_contracts],
                        "moral_ledger": [asdict(e) for e in inst.moral_ledger.entries[-60:]],
                    }
            world_blobs["agent_institutions"] = inst_map
            if city_market is not None:
                world_blobs["city_market"] = {
                    cid: asdict(c) for cid, c in city_market.commodities.items()
                }

            for key, payload in world_blobs.items():
                conn.execute(
                    "INSERT OR REPLACE INTO world_state (key, value_json, updated_at) VALUES (?, ?, ?)",
                    (key, json.dumps(payload, ensure_ascii=False), now),
                )

            # 2. Reemplazar tablas de agentes instanciados en la misma transacción
            conn.execute("DELETE FROM agents;")

            for name, agent in world_server.active_agents.items():
                pad = agent.sheet.emotions.current_pad
                base_pad = agent.sheet.emotions.baseline_pad
                drives = agent.drives.to_dict() if hasattr(agent.drives, "to_dict") else {
                    "energy": agent.drives.energy,
                    "social_need": agent.drives.social_need,
                    "curiosity": agent.drives.curiosity,
                    "autonomy_drive": agent.drives.autonomy_drive,
                    "surprise_charge": agent.drives.surprise_charge,
                }
                tom_blob = {}
                if hasattr(agent.sheet, "tom") and getattr(agent.sheet.tom, "mental_models", None):
                    for tname, tm in agent.sheet.tom.mental_models.items():
                        tom_blob[tname] = {
                            "target_name": tm.target_name,
                            "inferred_role_intent": tm.inferred_role_intent,
                            "perceived_goals": list(getattr(tm, "perceived_goals", []) or []),
                            "suspicion_level": float(tm.suspicion_level),
                            "detected_deceptions": list(getattr(tm, "detected_deceptions", []) or []),
                            "attributed_world_beliefs": dict(getattr(tm, "attributed_world_beliefs", {}) or {}),
                            "second_order_beliefs": dict(getattr(tm, "second_order_beliefs", {}) or {}),
                        }
                inv_blob = {
                    "items": [
                        {
                            "id": it.id,
                            "name": it.name,
                            "display_name": it.display_name,
                            "weight_kg": float(getattr(it, "weight_kg", 0.5)),
                            "affordances": list(getattr(it, "affordances", []) or []),
                            "properties": dict(getattr(it, "properties", {}) or {}),
                        }
                        for it in getattr(agent.sheet.inventory, "items", {}).values()
                    ],
                    "equipped": dict(getattr(agent.sheet.inventory, "equipped", {}) or {}),
                }
                conn.execute(
                    """
                    INSERT INTO agents (
                        name, role, current_goal, autonomy_unlocked, internal_tick,
                        pad_json, baseline_pad_json, active_emotion, drives_json,
                        silver_coins, beliefs_json, tom_models_json, inventory_json, updated_at
                    ) VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
                    """,
                    (
                        name,
                        agent.role,
                        agent.current_goal,
                        1 if agent.autonomy_unlocked else 0,
                        getattr(agent, "internal_tick", world_server.chronos.tick),
                        json.dumps({"pleasure": pad.pleasure, "arousal": pad.arousal, "dominance": pad.dominance}),
                        json.dumps({"pleasure": base_pad.pleasure, "arousal": base_pad.arousal, "dominance": base_pad.dominance}),
                        agent.sheet.emotions.active_emotion_label,
                        json.dumps(drives),
                        float(agent.sheet.inventory.silver_coins),
                        json.dumps(agent.memory.beliefs, ensure_ascii=False),
                        json.dumps(tom_blob, ensure_ascii=False),
                        json.dumps(inv_blob, ensure_ascii=False, default=str),
                        now,
                    ),
                )
                counts["agents_saved"] += 1

                cortex = getattr(agent.memory, "cortex", None)
                if not cortex:
                    continue

                # Core Memory Blocks
                for label, blk in cortex.core_memory.blocks.items():
                    conn.execute(
                        """
                        INSERT INTO core_memory_blocks (agent_name, label, description, value, char_limit, read_only)
                        VALUES (?, ?, ?, ?, ?, ?)
                        """,
                        (name, label, blk.description, blk.value, blk.char_limit, 1 if blk.read_only else 0),
                    )

                # Cortex Memories
                for item in cortex.items.values():
                    conn.execute(
                        """
                        INSERT INTO cortex_memories (
                            id, agent_name, modality, content, tick, timestamp, importance,
                            emotional_valence, confidence, provenance_type, source_agent,
                            entities_json, keywords_json, metadata_json, is_active, embedding_json
                        ) VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
                        """,
                        (
                            item.id, name, item.modality, item.content, item.tick, item.timestamp,
                            item.importance, item.emotional_valence, item.confidence,
                            item.provenance_type, item.source_agent,
                            json.dumps(item.associated_entities, ensure_ascii=False),
                            json.dumps(item.keywords, ensure_ascii=False),
                            json.dumps(item.metadata, ensure_ascii=False, default=str),
                            1 if item.is_active else 0,
                            json.dumps(item.embedding) if item.embedding is not None else None,
                        ),
                    )
                    counts["memories_saved"] += 1

                # Bi-Temporal Facts
                for fact in cortex.bi_temporal.facts.values():
                    conn.execute(
                        """
                        INSERT INTO bitemporal_facts (
                            id, agent_name, subject, predicate, object_value, confidence,
                            event_tick, asserted_tick, valid_until_tick, superseded_by_id,
                            is_current, source_type, source_agent, tags_json
                        ) VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
                        """,
                        (
                            fact.id, name, fact.subject, fact.predicate, fact.object_value,
                            fact.confidence, fact.event_tick, fact.asserted_tick,
                            fact.valid_until_tick, fact.superseded_by_id,
                            1 if fact.is_current else 0, fact.source_type, fact.source_agent,
                            json.dumps(fact.tags, ensure_ascii=False),
                        ),
                    )
                    counts["facts_saved"] += 1

                # Entity Relations
                for rel in cortex.relations:
                    conn.execute(
                        """
                        INSERT OR REPLACE INTO entity_relations (
                            agent_name, source_entity, target_entity, relation_type,
                            weight, sentiment, established_tick, notes
                        ) VALUES (?, ?, ?, ?, ?, ?, ?, ?)
                        """,
                        (
                            name, rel.source_entity, rel.target_entity, rel.relation_type,
                            rel.weight, rel.sentiment, rel.established_tick, rel.notes,
                        ),
                    )
                    counts["relations_saved"] += 1

                # Procedural Skills
                if getattr(cortex, "skill_library", None):
                    for sk_id, sk in cortex.skill_library.skills.items():
                        conn.execute(
                            "INSERT INTO procedural_skills (agent_name, skill_id, skill_json) VALUES (?, ?, ?)",
                            (name, sk_id, json.dumps(asdict(sk), ensure_ascii=False)),
                        )
                        counts["skills_saved"] += 1

                # Archival Documents
                for doc_id, doc in getattr(cortex, "archival_documents", {}).items():
                    conn.execute(
                        "INSERT INTO archival_documents (agent_name, doc_id, doc_json) VALUES (?, ?, ?)",
                        (name, doc_id, json.dumps(doc, ensure_ascii=False)),
                    )
                    counts["archival_docs_saved"] += 1

        return {
            "success": True,
            "db_path": self.db_path,
            "tick": world_server.chronos.tick,
            "saved_at": now,
            **counts,
        }

    def load_world(self, world_server, city_market: Optional[Any] = None) -> Dict[str, Any]:
        """Restaura el estado del mundo y de todos los agentes guardados desde SQLite."""
        if city_market is None and getattr(world_server, "city_market", None) is not None:
            city_market = world_server.city_market
        with self._connect() as conn:
            ws_rows = {row["key"]: json.loads(row["value_json"]) for row in conn.execute("SELECT key, value_json FROM world_state")}
            if not ws_rows:
                return {"success": False, "reason": "La base de datos está vacía; no hay sesión guardada."}

            schema_notes = apply_schema_migrations(ws_rows)

            # 0. Restaurar época y escenario ANTES de mapas, parcelas, genealogía y censo
            # (evita mezclar dos mundos cuando se carga una partida de otra época)
            if "engine_metadata" in ws_rows:
                em = ws_rows["engine_metadata"]
                saved_era_id = em.get("era_id")
                saved_scen_id = em.get("scenario_id")
                cur_era_id = getattr(getattr(world_server, "era_package", None), "era_id", None)
                cur_scen_id = getattr(getattr(world_server, "scenario", None), "scenario_id", None)
                restored_era = None
                if em.get("era_package") and hasattr(world_server, "era_package"):
                    restored_era = EraPackage.from_dict(em["era_package"])
                    world_server.era_package = restored_era
                    world_server.era_coexistence = em.get("era_coexistence")
                    world_server.world_seed = em.get("world_seed")
                    if world_server.world_seed is not None and hasattr(world_server.chronos, "seed_rng"):
                        world_server.chronos.seed_rng(world_server.world_seed)
                    if hasattr(world_server, "governance"):
                        world_server.governance.era_package = restored_era
                        world_server.governance.factions_catalog = dict(restored_era.factions)
                    if hasattr(world_server, "chronos") and getattr(restored_era, "calendar", None) is not None:
                        if hasattr(world_server.chronos, "configure_calendar"):
                            world_server.chronos.configure_calendar(
                                ticks_per_day=restored_era.calendar.ticks_per_day,
                                days_per_year=restored_era.calendar.days_per_year,
                            )
                restored_scenario = None
                if em.get("scenario"):
                    restored_scenario = Scenario.from_dict(em["scenario"])
                elif saved_scen_id or saved_era_id:
                    restored_scenario = EraRegistry.get_scenario(
                        scenario_id=saved_scen_id,
                        era_id=saved_era_id or cur_era_id or "aethelgard_medieval",
                    )

                cross_world = (
                    (saved_scen_id and saved_scen_id != cur_scen_id)
                    or (saved_era_id and saved_era_id != cur_era_id)
                )
                if restored_scenario is not None:
                    world_server.scenario = restored_scenario
                    # Reconstruir siempre la topología espacial (priorizando topology_state si hubo expansión en runtime — H5)
                    topo_saved = ws_rows.get("topology_state")
                    if isinstance(topo_saved, dict) and topo_saved.get("biomes"):
                        restored_topo = SpatialTopologyNetwork.from_biomes_dict(
                            topo_saved["biomes"],
                            passes_raw=topo_saved.get("passes") or None,
                            hub_biome_id=topo_saved.get("hub_biome_id") or restored_scenario.hub_biome_id,
                        )
                    else:
                        restored_topo = SpatialTopologyNetwork.from_scenario(restored_scenario)
                    world_server.topology = restored_topo
                    if hasattr(world_server, "chronos"):
                        world_server.chronos.topology = restored_topo
                        world_server.chronos.hub_biome_id = restored_topo.hub_biome_id
                if cross_world and restored_scenario is not None:
                    world_server.locations.clear()
                    world_server.buildable_plots.clear()
                    world_server.npcs.clear()
                    world_server.active_agents.clear()
                    if restored_scenario.locations:
                        locs, plots = build_locations_and_plots_from_scenario(restored_scenario)
                        for loc in locs:
                            world_server.locations[loc.id] = loc
                        for p in plots:
                            world_server.buildable_plots[p.id] = p
                        for n in restored_scenario.npcs:
                            world_server.npcs[n["name"]] = dict(n)
                    elif restored_scenario.use_default_aethelgard_catalog:
                        for loc in get_all_locations():
                            world_server.locations[loc.id] = loc
                        for p in get_all_plots():
                            world_server.buildable_plots[p.id] = p
                        for n in get_all_npcs():
                            world_server.npcs[n["name"]] = dict(n)
                    if hasattr(world_server, "governance"):
                        world_server.governance.register_population_factions(world_server.npcs, world_server.locations)
                    if hasattr(world_server, "kinship"):
                        world_server.kinship.initialize_from_catalog(world_server.npcs, world_server.locations)
                if em.get("start_year") is not None:
                    world_server.chronos.start_year = int(em["start_year"])
                if em.get("year_suffix") is not None:
                    world_server.chronos.year_suffix = em["year_suffix"]
                if hasattr(world_server, "migrations"):
                    world_server.migrations = [MigrationRecord(**m) for m in em.get("migrations", [])]
                    if schema_notes:
                        world_server.migrations.append(MigrationRecord(
                            migration_id=f"schema_mig_{world_server.chronos.tick}_{len(world_server.migrations)+1:03d}",
                            from_engine_version=str(em.get("engine_version", "1.0.0")),
                            to_engine_version=ENGINE_VERSION,
                            from_era_id=str(saved_era_id or "aethelgard_medieval"),
                            to_era_id=getattr(getattr(world_server, "era_package", None), "era_id", "aethelgard_medieval"),
                            applied_tick=world_server.chronos.tick,
                            changes=schema_notes,
                            compatibility_mode="schema_upgrade",
                        ))
            elif hasattr(world_server, "migrations"):
                # Base de datos legacy v1 -> registrar migración automática no destructiva a esquema v2
                world_server.migrations.append(MigrationRecord(
                    migration_id=f"schema_v1_to_v2_{world_server.chronos.tick}",
                    from_engine_version="1.0.0",
                    to_engine_version=ENGINE_VERSION,
                    from_era_id="aethelgard_medieval",
                    to_era_id=getattr(getattr(world_server, "era_package", None), "era_id", "aethelgard_medieval"),
                    applied_tick=world_server.chronos.tick,
                    changes=["Migración automática no destructiva de esquema SQLite v1 -> v2."],
                    compatibility_mode="schema_upgrade",
                ))

            # 1. Restaurar Chronos (incluyendo calendario personalizado ticks_per_day/days_per_year — H5)
            if "chronos" in ws_rows:
                ch = ws_rows["chronos"]
                if (ch.get("ticks_per_day") is not None or ch.get("days_per_year") is not None) and hasattr(world_server.chronos, "configure_calendar"):
                    world_server.chronos.configure_calendar(
                        ticks_per_day=int(ch.get("ticks_per_day", world_server.chronos.ticks_per_day)),
                        days_per_year=int(ch.get("days_per_year", world_server.chronos.days_per_year)),
                    )
                world_server.chronos.tick = int(ch.get("tick", 0))
                if ch.get("biome_weathers"):
                    world_server.chronos.biome_weathers = dict(ch["biome_weathers"])
                if ch.get("biome_durations"):
                    world_server.chronos.biome_durations = dict(ch["biome_durations"])

            # 1b. Restaurar ubicaciones añadidas dinámicamente en tiempo de ejecución (H5)
            if "locations_catalog" in ws_rows and isinstance(ws_rows["locations_catalog"], dict):
                from dataclasses import fields as _dc_fields
                valid_loc_fields = {f.name for f in _dc_fields(LocationSpace)}
                for lid, ldata in ws_rows["locations_catalog"].items():
                    if lid not in world_server.locations and isinstance(ldata, dict):
                        clean_loc = {k: v for k, v in ldata.items() if k in valid_loc_fields}
                        clean_loc.setdefault("id", lid)
                        clean_loc.setdefault("name", lid)
                        clean_loc.setdefault("region", "valle")
                        clean_loc.setdefault("space_type", "public")
                        world_server.locations[lid] = LocationSpace(**clean_loc)

            # 2. Restaurar parcelas edificables (incluyendo solares expandidos dinámicamente)
            if "buildable_plots" in ws_rows:
                for pid, pdata in ws_rows["buildable_plots"].items():
                    plot = world_server.buildable_plots.get(pid)
                    if plot is None and isinstance(pdata, dict):
                        plot = BuildablePlot(
                            id=str(pdata.get("id", pid)),
                            name=str(pdata.get("name", pid)),
                            region=str(pdata.get("region", "valle")),
                            area_m2=int(pdata.get("area_m2", 120)),
                            required_wood=int(pdata.get("required_wood", 30)),
                            required_stone=int(pdata.get("required_stone", 20)),
                        )
                        world_server.buildable_plots[pid] = plot
                    if plot:
                        plot.current_wood = int(pdata.get("current_wood", 0))
                        plot.current_stone = int(pdata.get("current_stone", 0))
                        plot.is_constructed = bool(pdata.get("is_constructed", False))
                        plot.building_name = pdata.get("building_name")
                        plot.builder_id = pdata.get("builder_id")

            # 2b. Restaurar genealogía, NPCs dinámicos nacidos, vínculos y secretos (Fase 7) ANTES de npc_runtime
            if "kinship_state" in ws_rows and hasattr(world_server, "kinship"):
                world_server.kinship.load_dict(ws_rows["kinship_state"], world_server=world_server)
            if "social_bonds_state" in ws_rows and hasattr(world_server, "social_bonds"):
                world_server.social_bonds.load_dict(ws_rows["social_bonds_state"])
            if "secrets_drama_state" in ws_rows and hasattr(world_server, "secrets_drama"):
                world_server.secrets_drama.load_dict(ws_rows["secrets_drama_state"])
            if "health_justice_state" in ws_rows and hasattr(world_server, "health_justice"):
                world_server.health_justice.load_dict(ws_rows["health_justice_state"], world_server=world_server)

            # 3. Restaurar censo autoritativo vivo de NPCs y reconstruir loc.occupants limpio
            if "npc_census" in ws_rows and isinstance(ws_rows["npc_census"], dict):
                deceased_set = set(getattr(getattr(world_server, "kinship", None), "deceased_npcs", {}).keys())
                world_server.npcs.clear()
                for name, full_npc in ws_rows["npc_census"].items():
                    if name in deceased_set or not full_npc.get("alive", True):
                        continue
                    world_server.npcs[name] = dict(full_npc)
                for aname in list(world_server.active_agents.keys()):
                    if aname not in world_server.npcs:
                        world_server.active_agents.pop(aname, None)

            if "npc_runtime" in ws_rows:
                living_keys = set(ws_rows["npc_runtime"].keys())
                deceased_set = set(getattr(getattr(world_server, "kinship", None), "deceased_npcs", {}).keys())
                for extra_name in list(world_server.npcs.keys()):
                    if extra_name not in living_keys or extra_name in deceased_set:
                        world_server.npcs.pop(extra_name, None)
                        world_server.active_agents.pop(extra_name, None)
                for loc in world_server.locations.values():
                    loc.occupants.clear()
                for name, ndata in ws_rows["npc_runtime"].items():
                    if name in deceased_set:
                        continue
                    npc = world_server.npcs.get(name)
                    if not npc:
                        continue
                    loc_id = ndata.get("current_location") or npc.get("current_location")
                    if loc_id in world_server.locations:
                        npc["current_location"] = loc_id
                        if name not in world_server.locations[loc_id].occupants:
                            world_server.locations[loc_id].occupants.append(name)
                    if ndata.get("residence_id"):
                        npc["residence_id"] = ndata["residence_id"]
                    if ndata.get("age") is not None:
                        npc["age"] = int(ndata["age"])
                    if ndata.get("life_stage"):
                        npc["life_stage"] = ndata["life_stage"]
                    if ndata.get("role"):
                        npc["role"] = ndata["role"]
                    if ndata.get("pad"):
                        npc["pad"] = ndata["pad"]

            # 4. Restaurar historiales y eventos autónomos
            world_server.location_dialogue_history = ws_rows.get("location_dialogue_history", {})
            world_server.whisper_dialogue_history = ws_rows.get("whisper_dialogue_history", {})
            world_server.simulation.autonomous_events_log = ws_rows.get("autonomous_events_log", [])

            # 5. Restaurar mercado de recursos de forma autoritativa y sincronizar contexto de época (H5)
            if city_market is not None and hasattr(world_server, "era_package") and hasattr(city_market, "set_era_context"):
                city_market.set_era_context(world_server.era_package)
            if city_market is not None and "city_market" in ws_rows:
                saved_mkt = ws_rows["city_market"]
                for stale_cid in list(city_market.commodities.keys()):
                    if stale_cid not in saved_mkt:
                        city_market.commodities.pop(stale_cid, None)
                for cid, cdata in saved_mkt.items():
                    comm = city_market.commodities.get(cid)
                    if comm:
                        comm.total_stock = float(cdata.get("total_stock", comm.total_stock))
                        comm.current_price = float(cdata.get("current_price", comm.current_price))
                        comm.producer_npc = cdata.get("producer_npc", comm.producer_npc)
                        comm.source_skill_id = cdata.get("source_skill_id", comm.source_skill_id)
                        comm.category = cdata.get("category", comm.category)
                        comm.origin_book = cdata.get("origin_book", comm.origin_book)
                        if "origin_biome" in cdata and cdata["origin_biome"] is not None:
                            comm.origin_biome = cdata["origin_biome"]
                    else:
                        city_market.commodities[cid] = MarketCommodity(
                            id=cdata.get("id", cid),
                            name=cdata.get("name", cid),
                            base_price=float(cdata.get("base_price", 10.0)),
                            current_price=float(cdata.get("current_price", 10.0)),
                            total_stock=float(cdata.get("total_stock", 2.0)),
                            daily_consumption=float(cdata.get("daily_consumption", 1.5)),
                            min_price=float(cdata.get("min_price", 1.0)),
                            max_price=float(cdata.get("max_price", 500.0)),
                            producer_npc=cdata.get("producer_npc"),
                            source_skill_id=cdata.get("source_skill_id"),
                            category=cdata.get("category", "artesania"),
                            origin_book=cdata.get("origin_book"),
                            origin_biome=cdata.get("origin_biome"),
                        )

            # 5c. Restaurar gobernanza emergente, ciencia, historia, multiescala, reglas y autonomía científica
            if "governance_state" in ws_rows and hasattr(world_server, "governance"):
                world_server.governance.load_dict(ws_rows["governance_state"])
            if "agency_toolbox_state" in ws_rows and hasattr(world_server, "agency_toolbox"):
                world_server.agency_toolbox.load_dict(ws_rows["agency_toolbox_state"])
            if "world_history_state" in ws_rows and hasattr(world_server, "world_history"):
                world_server.world_history.load_dict(ws_rows["world_history_state"])
            if "continuity_state" in ws_rows and hasattr(world_server, "continuity"):
                world_server.continuity.load_dict(ws_rows["continuity_state"])
            if "science_state" in ws_rows and hasattr(world_server, "science"):
                world_server.science.load_dict(ws_rows["science_state"])
            if "multiscale_state" in ws_rows and hasattr(world_server, "multiscale"):
                world_server.multiscale.load_dict(ws_rows["multiscale_state"])
            if "rule_extensions_state" in ws_rows and hasattr(world_server, "rule_extensions"):
                world_server.rule_extensions.load_dict(ws_rows["rule_extensions_state"])
            if "multi_society_state" in ws_rows and hasattr(world_server, "multi_society"):
                world_server.multi_society.load_dict(ws_rows["multi_society_state"])
            if "science_driver_state" in ws_rows and hasattr(world_server, "simulation") and hasattr(world_server.simulation, "science_driver"):
                world_server.simulation.science_driver.load_dict(ws_rows["science_driver_state"])
            saved_inst_map = ws_rows.get("agent_institutions", {})

            # 6. Restaurar agentes instanciados y sus córtex completos
            loaded_agents = 0
            loaded_memories = 0
            loaded_facts = 0
            loaded_skills = 0

            for arow in conn.execute("SELECT * FROM agents"):
                name = arow["name"]
                agent = world_server.get_or_create_full_agent(name)
                if not agent:
                    continue

                agent.role = arow["role"]
                agent.sheet.current_role = arow["role"]
                agent.current_goal = arow["current_goal"]
                agent.autonomy_unlocked = bool(arow["autonomy_unlocked"])
                agent.internal_tick = int(arow["internal_tick"])

                pad = json.loads(arow["pad_json"])
                base_pad = json.loads(arow["baseline_pad_json"])
                agent.sheet.emotions.current_pad.pleasure = pad["pleasure"]
                agent.sheet.emotions.current_pad.arousal = pad["arousal"]
                agent.sheet.emotions.current_pad.dominance = pad["dominance"]
                agent.sheet.emotions.baseline_pad.pleasure = base_pad["pleasure"]
                agent.sheet.emotions.baseline_pad.arousal = base_pad["arousal"]
                agent.sheet.emotions.baseline_pad.dominance = base_pad["dominance"]
                agent.sheet.emotions.active_emotion_label = arow["active_emotion"]

                if name in world_server.npcs:
                    world_server.npcs[name]["pad"] = {
                        "pleasure": round(pad["pleasure"], 2),
                        "arousal": round(pad["arousal"], 2),
                        "dominance": round(pad["dominance"], 2),
                    }

                drives = json.loads(arow["drives_json"])
                if hasattr(agent.drives, "load_dict"):
                    agent.drives.load_dict(drives)
                else:
                    agent.drives.energy = drives.get("energy", 0.8)
                    agent.drives.social_need = drives.get("social_need", 0.5)
                    agent.drives.curiosity = drives.get("curiosity", 0.6)
                    agent.drives.autonomy_drive = drives.get("autonomy_drive", 0.7)
                    agent.drives.surprise_charge = drives.get("surprise_charge", 0.0)
                agent.sheet.inventory.silver_coins = float(arow["silver_coins"])
                # Restaurar inventario físico de ítems y equipamiento (incluyendo tecnología emergente Fase C)
                if "inventory_json" in arow.keys() and arow["inventory_json"]:
                    inv_loaded = json.loads(arow["inventory_json"])
                    agent.sheet.inventory.items.clear()
                    for it_d in inv_loaded.get("items", []):
                        agent.sheet.inventory.add_item(
                            PhysicalItem(
                                id=str(it_d.get("id", "item")),
                                name=str(it_d.get("name", "Objeto")),
                                display_name=str(it_d.get("display_name", it_d.get("name", "Objeto"))),
                                weight_kg=float(it_d.get("weight_kg", 0.5)),
                                affordances=list(it_d.get("affordances", []) or []),
                                properties=dict(it_d.get("properties", {}) or {}),
                            )
                        )
                    if hasattr(agent.sheet.inventory, "equipped") and isinstance(inv_loaded.get("equipped"), dict):
                        agent.sheet.inventory.equipped = dict(inv_loaded["equipped"])
                agent.memory.beliefs = json.loads(arow["beliefs_json"])

                # Restaurar modelos TheoryOfMind (sospecha, engaños, creencias 2º orden)
                if "tom_models_json" in arow.keys() and arow["tom_models_json"] and hasattr(agent.sheet, "tom"):
                    tom_loaded = json.loads(arow["tom_models_json"])
                    agent.sheet.tom.mental_models.clear()
                    for tname, tdata in tom_loaded.items():
                        agent.sheet.tom.mental_models[tname] = MentalModelOfOther(
                            target_name=tdata.get("target_name", tname),
                            inferred_role_intent=tdata.get("inferred_role_intent", "Neutral"),
                            perceived_goals=list(tdata.get("perceived_goals", [])),
                            second_order_beliefs=dict(tdata.get("second_order_beliefs", {})),
                            attributed_world_beliefs=dict(tdata.get("attributed_world_beliefs", {})),
                            suspicion_level=float(tdata.get("suspicion_level", 0.10)),
                            detected_deceptions=list(tdata.get("detected_deceptions", [])),
                        )

                cortex = agent.memory.cortex
                # Restaurar Core Memory Blocks
                cortex.core_memory.blocks.clear()
                for brow in conn.execute("SELECT * FROM core_memory_blocks WHERE agent_name = ?", (name,)):
                    cortex.core_memory.blocks[brow["label"]] = CoreMemoryBlock(
                        label=brow["label"],
                        description=brow["description"],
                        value=brow["value"],
                        char_limit=int(brow["char_limit"]),
                        read_only=bool(brow["read_only"]),
                    )

                # Restaurar Cortex Memories
                cortex.items.clear()
                max_item_num = 0
                for mrow in conn.execute("SELECT * FROM cortex_memories WHERE agent_name = ?", (name,)):
                    item = CognitiveMemoryItem(
                        id=mrow["id"],
                        modality=mrow["modality"],
                        content=mrow["content"],
                        tick=int(mrow["tick"]),
                        timestamp=float(mrow["timestamp"]),
                        importance=float(mrow["importance"]),
                        emotional_valence=float(mrow["emotional_valence"]),
                        confidence=float(mrow["confidence"]),
                        provenance_type=mrow["provenance_type"],
                        source_agent=mrow["source_agent"],
                        associated_entities=json.loads(mrow["entities_json"]),
                        keywords=json.loads(mrow["keywords_json"]),
                        metadata=json.loads(mrow["metadata_json"]),
                        is_active=bool(mrow["is_active"]),
                        embedding=json.loads(mrow["embedding_json"]) if mrow["embedding_json"] else None,
                    )
                    cortex.items[item.id] = item
                    for ent in item.associated_entities:
                        cortex.entities.add(ent)
                    max_item_num = max(max_item_num + 1, _extract_trailing_int(item.id))
                    loaded_memories += 1
                cortex._item_counter = max(cortex._item_counter, max_item_num)

                # Restaurar Bi-Temporal Facts
                cortex.bi_temporal.facts.clear()
                fact_cnt = 0
                for frow in conn.execute("SELECT * FROM bitemporal_facts WHERE agent_name = ?", (name,)):
                    fact = TemporalFact(
                        id=frow["id"],
                        subject=frow["subject"],
                        predicate=frow["predicate"],
                        object_value=frow["object_value"],
                        confidence=float(frow["confidence"]),
                        event_tick=int(frow["event_tick"]),
                        asserted_tick=int(frow["asserted_tick"]),
                        valid_until_tick=frow["valid_until_tick"],
                        superseded_by_id=frow["superseded_by_id"],
                        is_current=bool(frow["is_current"]),
                        source_type=frow["source_type"],
                        source_agent=frow["source_agent"],
                        tags=json.loads(frow["tags_json"]),
                    )
                    cortex.bi_temporal.facts[fact.id] = fact
                    fact_cnt = max(fact_cnt + 1, _extract_trailing_int(fact.id))
                    loaded_facts += 1
                cortex.bi_temporal._counter = max(cortex.bi_temporal._counter, fact_cnt)

                # Restaurar Entity Relations
                cortex.relations.clear()
                for rrow in conn.execute("SELECT * FROM entity_relations WHERE agent_name = ?", (name,)):
                    cortex.entities.add(rrow["source_entity"])
                    cortex.entities.add(rrow["target_entity"])
                    cortex.relations.append(EntityRelation(
                        source_entity=rrow["source_entity"],
                        target_entity=rrow["target_entity"],
                        relation_type=rrow["relation_type"],
                        weight=float(rrow["weight"]),
                        sentiment=float(rrow["sentiment"]),
                        established_tick=int(rrow["established_tick"]),
                        notes=rrow["notes"],
                    ))

                # Restaurar SkillLibrary
                cortex.skill_library.skills.clear()
                for srow in conn.execute("SELECT skill_json FROM procedural_skills WHERE agent_name = ?", (name,)):
                    sdata = json.loads(srow["skill_json"])
                    steps = [SkillStep(**st) for st in sdata.pop("steps", [])]
                    skill = ExecutableSkill(steps=steps, **sdata)
                    cortex.skill_library.register_skill(skill)
                    loaded_skills += 1

                # Restaurar Archival Documents
                cortex.archival_documents.clear()
                for drow in conn.execute("SELECT doc_id, doc_json FROM archival_documents WHERE agent_name = ?", (name,)):
                    cortex.archival_documents[drow["doc_id"]] = json.loads(drow["doc_json"])

                # Restaurar instituciones sociales (facciones, contratos, libro moral — Fase 6)
                if name in saved_inst_map and hasattr(agent.sheet, "institutions"):
                    idata = saved_inst_map[name]
                    inst = agent.sheet.institutions
                    inst.factions = list(idata.get("factions", inst.factions))
                    inst.active_contracts = [SocialContract(**c) for c in idata.get("active_contracts", [])]
                    inst.moral_ledger.entries = [MoralDebtEntry(**e) for e in idata.get("moral_ledger", [])]

                loaded_agents += 1

        return {
            "success": True,
            "db_path": self.db_path,
            "tick": world_server.chronos.tick,
            "time_str": world_server.chronos.formatted_time,
            "agents_loaded": loaded_agents,
            "memories_loaded": loaded_memories,
            "facts_loaded": loaded_facts,
            "skills_loaded": loaded_skills,
        }

    def export_json(self, world_server, output_path: Optional[str] = None,
                    city_market: Optional[Any] = None) -> Dict[str, Any]:
        """Exporta un volcado científico completo en JSON para análisis reproducible."""
        if output_path is None:
            export_dir = os.path.join(os.path.dirname(os.path.abspath(self.db_path)), "exports")
            os.makedirs(export_dir, exist_ok=True)
            output_path = os.path.join(export_dir, f"aethelgard_tick_{world_server.chronos.tick}.json")
        else:
            parent = os.path.dirname(os.path.abspath(output_path))
            if parent:
                os.makedirs(parent, exist_ok=True)

        agents_dump: Dict[str, Any] = {}
        for name, ag in world_server.active_agents.items():
            cortex = getattr(ag.memory, "cortex", None)
            agents_dump[name] = {
                "name": ag.name,
                "role": ag.role,
                "autonomy_unlocked": ag.autonomy_unlocked,
                "current_goal": ag.current_goal,
                "silver_coins": ag.sheet.inventory.silver_coins,
                "pad": {
                    "pleasure": ag.sheet.emotions.current_pad.pleasure,
                    "arousal": ag.sheet.emotions.current_pad.arousal,
                    "dominance": ag.sheet.emotions.current_pad.dominance,
                    "label": ag.sheet.emotions.active_emotion_label,
                },
                "drives": asdict(ag.drives),
                "beliefs": ag.memory.beliefs,
                "cortex": cortex.to_diagnostics_dict() if cortex else {},
                "cortex_memories": [asdict(m) for m in cortex.items.values()] if cortex else [],
            }

        snapshot = {
            "exported_at": time.time(),
            "world": "Aethelgard v40",
            "chronos": {
                "tick": world_server.chronos.tick,
                "time_str": world_server.chronos.formatted_time,
                "day": world_server.chronos.total_days,
                "season": world_server.chronos.season["id"],
                "biome_weathers": world_server.chronos.biome_weathers,
            },
            "summary": {
                "total_npcs": len(world_server.npcs),
                "instantiated_agents": len(world_server.active_agents),
                "total_locations": len(world_server.locations),
                "constructed_plots": sum(1 for p in world_server.buildable_plots.values() if p.is_constructed),
            },
            "market": {cid: asdict(c) for cid, c in city_market.commodities.items()} if city_market else {},
            "agents": agents_dump,
        }

        with open(output_path, "w", encoding="utf-8") as fh:
            json.dump(snapshot, fh, ensure_ascii=False, indent=2, default=str)

        return {
            "success": True,
            "export_path": output_path,
            "instantiated_agents": len(agents_dump),
            "tick": world_server.chronos.tick,
        }
