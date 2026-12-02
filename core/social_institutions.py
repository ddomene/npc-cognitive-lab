"""
Módulo de Instituciones Sociales, Economía y Contratos (Inspirado en Project Sid).
Modela acuerdos bilaterales con plazos, deudas morales (favores/agravios)
y membresía en gremios y facciones de Aethelgard.
"""
from dataclasses import dataclass, field
from typing import Dict, List, Any, Optional
import time

@dataclass
class SocialContract:
    """Contrato o compromiso explícito entre dos agentes."""
    id: str
    initiator_name: str
    counterparty_name: str
    description_terms: str
    compensation_terms: str
    deadline_tick: int
    created_tick: int
    status: str = "active"  # 'active', 'fulfilled', 'breached'
    breach_penalty_reputation: float = 0.40

    def is_expired(self, current_tick: int) -> bool:
        return self.status == "active" and current_tick > self.deadline_tick

@dataclass
class MoralDebtEntry:
    """Registro cualitativo de un favor o agravio moral."""
    agent_name: str
    debt_type: str  # 'favor' (positivo) o 'agravio' (negativo)
    magnitude: float  # 0.1 (menor) a 1.0 (vital)
    narrative_reason: str
    timestamp: float = field(default_factory=time.time)

class MoralLedger:
    """Libro de deudas morales y lealtades personales."""
    MAX_ENTRIES = 200

    def __init__(self, owner_name: str):
        self.owner_name = owner_name
        self.entries: List[MoralDebtEntry] = []

    def _trim_entries(self):
        if len(self.entries) > self.MAX_ENTRIES:
            self.entries = self.entries[-self.MAX_ENTRIES:]

    def record_favor(self, agent_name: str, magnitude: float, reason: str):
        self.entries.append(MoralDebtEntry(
            agent_name=agent_name,
            debt_type='favor',
            magnitude=min(1.0, magnitude),
            narrative_reason=reason
        ))
        self._trim_entries()

    def record_grievance(self, agent_name: str, magnitude: float, reason: str):
        self.entries.append(MoralDebtEntry(
            agent_name=agent_name,
            debt_type='agravio',
            magnitude=min(1.0, magnitude),
            narrative_reason=reason
        ))
        self._trim_entries()

    def get_net_moral_balance(self, agent_name: str) -> float:
        """Calcula el balance moral neto hacia otro agente (-1.0 a +1.0)."""
        score = 0.0
        for e in self.entries:
            if e.agent_name.lower() == agent_name.lower():
                if e.debt_type == 'favor':
                    score += e.magnitude
                else:
                    score -= e.magnitude
        return max(-1.0, min(1.0, score))

    def list_summary(self) -> List[str]:
        lines = []
        for e in self.entries:
            symbol = "✓ FAVOR" if e.debt_type == 'favor' else "✗ AGRAVIO"
            lines.append(f"{symbol} [{e.agent_name} | {e.magnitude:.2f}]: {e.narrative_reason}")
        return lines

class SocialInstitutionsManager:
    """Gestor de contratos sociales, economía y facciones."""
    MAX_ARCHIVED_CONTRACTS = 60

    def __init__(self, agent_name: str):
        self.agent_name = agent_name
        self.moral_ledger = MoralLedger(owner_name=agent_name)
        self.active_contracts: List[SocialContract] = []
        self.factions: List[str] = []

    def _prune_closed_contracts(self):
        closed = [c for c in self.active_contracts if c.status != "active"]
        if len(closed) > self.MAX_ARCHIVED_CONTRACTS:
            actives = [c for c in self.active_contracts if c.status == "active"]
            self.active_contracts = actives + closed[-self.MAX_ARCHIVED_CONTRACTS:]

    def create_contract(self, counterparty: str, terms: str, compensation: str,
                        current_tick: int, duration_ticks: int = 20) -> SocialContract:
        c_id = f"cntr_{self.agent_name[:3]}_{counterparty[:3]}_{current_tick}_{len(self.active_contracts)+1}"
        contract = SocialContract(
            id=c_id,
            initiator_name=self.agent_name,
            counterparty_name=counterparty,
            description_terms=terms,
            compensation_terms=compensation,
            deadline_tick=current_tick + duration_ticks,
            created_tick=current_tick
        )
        self.active_contracts.append(contract)
        self._prune_closed_contracts()
        return contract

    def fulfill_contract(self, contract_id: str) -> bool:
        for c in self.active_contracts:
            if c.id == contract_id and c.status == "active":
                c.status = "fulfilled"
                self.moral_ledger.record_favor(
                    agent_name=c.counterparty_name if self.agent_name == c.initiator_name else c.initiator_name,
                    magnitude=0.35,
                    reason=f"Cumplió formalmente el contrato '{c.description_terms}'."
                )
                return True
        return False

    def check_expired_contracts(self, current_tick: int) -> List[SocialContract]:
        breached = []
        for c in self.active_contracts:
            if c.is_expired(current_tick):
                c.status = "breached"
                culprit = c.counterparty_name  # por defecto quien debía entregar
                self.moral_ledger.record_grievance(
                    agent_name=culprit,
                    magnitude=c.breach_penalty_reputation,
                    reason=f"Incumplió el plazo del contrato '{c.description_terms}'."
                )
                breached.append(c)
        return breached
