"""
Registro de métricas en formato JSON para análisis experimental.
"""
import json
import time

class ExperimentLogger:
    def __init__(self, filename: str = "experiment_trace.json"):
        self.filename = filename
        self.traces = []

    def log_event(self, tick: int, agent_state: dict, event: str, decision: str):
        entry = {
            "timestamp": time.time(),
            "tick": tick,
            "state": agent_state,
            "event": event,
            "decision": decision
        }
        self.traces.append(entry)

    def save(self):
        with open(self.filename, "w", encoding="utf-8") as f:
            json.dump(self.traces, f, indent=2, ensure_ascii=False)
