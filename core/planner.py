"""
Módulo de Planificación Jerárquica de Tareas (HTN) y Auto-Currículo (estilo Voyager) para Aethelgard.
Descompone anhelos existenciales y metas gremiales en planes computables con hitos,
precondiciones, detección de fallos y adaptación reflexiva.
"""
from dataclasses import dataclass, field
from typing import List, Dict, Any, Optional
import time


@dataclass
class AtomicAction:
    """Acción atómica ejecutable en Aethelgard."""
    id: str
    description: str
    action_type: str  # 'physical_use', 'talk', 'move', 'observe', 'acquire', 'prepare'
    target: str
    preconditions: Dict[str, Any] = field(default_factory=dict)
    completed: bool = False
    failed: bool = False
    failure_reason: Optional[str] = None


@dataclass
class Milestone:
    """Hito o sub-meta intermedia dentro del plan jerárquico."""
    id: str
    title: str
    description: str
    actions: List[AtomicAction] = field(default_factory=list)
    completed: bool = False

    def is_ready_for_next_action(self) -> Optional[AtomicAction]:
        for act in self.actions:
            if not act.completed and not act.failed:
                return act
        return None

    def mark_completed_if_done(self) -> bool:
        if self.actions and all(a.completed for a in self.actions):
            self.completed = True
            return True
        return False


@dataclass
class HierarchicalPlan:
    """Plan jerárquico completo derivado de un propósito u oficio."""
    goal_title: str
    high_level_purpose: str
    milestones: List[Milestone] = field(default_factory=list)
    created_at: float = field(default_factory=time.time)
    status: str = "active"  # 'active', 'completed', 'blocked', 'replanning'

    def current_milestone(self) -> Optional[Milestone]:
        for ms in self.milestones:
            if not ms.completed:
                return ms
        return None

    def next_action(self) -> Optional[AtomicAction]:
        ms = self.current_milestone()
        if ms:
            return ms.is_ready_for_next_action()
        return None


class AutoCurriculum:
    """
    Motor de auto-currículo (estilo Voyager) para Aethelgard:
    Genera metas acordes al oficio y estado de agencia, monitorea la ejecución
    y adapta el plan cuando encuentra obstáculos físicos o sociales.
    """
    def __init__(self, agent_name: str):
        self.agent_name = agent_name
        self.active_plan: Optional[HierarchicalPlan] = None
        self.failure_history: List[Dict[str, Any]] = []
        self.completed_goals_count: int = 0

    def generate_plan_from_existential_dream(self, dream: str, role: str,
                                             unlocked_autonomy: bool,
                                             workplace_id: str = "plaza_valle",
                                             leisure_spot_id: str = "taberna_el_roble") -> HierarchicalPlan:
        """Sintetiza un plan jerárquico ejecutable en salas reales a partir de los sueños y el oficio en Aethelgard."""
        ms_list = []
        work_loc = workplace_id or "plaza_valle"
        soc_loc = leisure_spot_id or "taberna_el_roble"
        dream_short = (dream or f"perfeccionar {role}").strip().rstrip(".")

        if unlocked_autonomy or "libre" in dream_short.lower() or "autonom" in dream_short.lower():
            plan_title = f"Propósito Autónomo: {dream_short[:56]}"
            purpose = f"Avanzar conscientemente hacia '{dream_short}' y fortalecer alianzas en Aethelgard."

            m1 = Milestone(
                id="ms_1_observacion",
                title="Documentar patrones y contrastar noticias en la comarca",
                description="Recorrer la plaza y la taberna contrastando hechos y rumores.",
                actions=[
                    AtomicAction(id="act_1_1", description="Observar novedades y movimientos en la Plaza Mayor", action_type="observe", target="plaza_valle"),
                    AtomicAction(id="act_1_2", description="Contrastar noticias con los vecinos en el punto de encuentro", action_type="talk", target=soc_loc)
                ]
            )
            m2 = Milestone(
                id="ms_2_alianzas",
                title="Consolidar oficio y red solidaria entre gremios",
                description="Acordar apoyo mutuo con artesanos y perfeccionar el obrador propio.",
                actions=[
                    AtomicAction(id="act_2_1", description="Revisar recursos y herramientas en el puesto propio", action_type="move", target=work_loc),
                    AtomicAction(id="act_2_2", description="Consultar crónicas y acuerdos gremiales en la Academia", action_type="observe", target="academia_gramatica")
                ]
            )
            ms_list = [m1, m2]

        elif "pan" in role.lower() or "horno" in dream_short.lower() or "levadura" in dream_short.lower():
            plan_title = f"Patrimonio Artesanal: {dream_short[:54]}"
            purpose = f"Cumplir '{dream_short}' cuidando la masa madre, la harina y el relevo del oficio."

            m1 = Milestone(
                id="ms_pan_1",
                title="Verificar masa madre y abasto de harina",
                description="Comprobar fermentación natural en la tahona y precios en la plaza.",
                actions=[
                    AtomicAction(id="act_p1", description="Revisar el cultivo de masa madre y horno en el obrador", action_type="physical_use", target=work_loc),
                    AtomicAction(id="act_p2", description="Contrastando abasto de harina y grano en la Plaza Mayor", action_type="observe", target="plaza_valle")
                ]
            )
            m2 = Milestone(
                id="ms_pan_2",
                title="Sostener entregas y compartir oficio",
                description="Coordinar pedidos de la posada y documentar la receta tradicional.",
                actions=[
                    AtomicAction(id="act_p3", description="Acordar pedidos de pan fresco con los vecinos", action_type="talk", target=soc_loc),
                    AtomicAction(id="act_p4", description="Hornear nueva hornada de centeno en el obrador", action_type="physical_use", target=work_loc)
                ]
            )
            ms_list = [m1, m2]

        else:
            plan_title = f"Meta Vital de {self.agent_name}: {dream_short[:48]}"
            purpose = f"Materializar '{dream_short}' desde el oficio de {role}."
            m1 = Milestone(
                id="ms_gen_1",
                title="Preparación del obrador y coordinación comunal",
                description="Revisar herramientas del puesto y contrastar acuerdos en el entorno.",
                actions=[
                    AtomicAction(id="act_g1", description=f"Preparar herramientas y materiales en su puesto de {role}", action_type="observe", target=work_loc),
                    AtomicAction(id="act_g2", description="Intercambiar novedades y acuerdos con la vecindad", action_type="talk", target=soc_loc)
                ]
            )
            ms_list = [m1]

        self.active_plan = HierarchicalPlan(
            goal_title=plan_title,
            high_level_purpose=purpose,
            milestones=ms_list
        )
        return self.active_plan

    def complete_current_action(self) -> Optional[Dict[str, Any]]:
        """Marca como completada la acción actual del plan HTN y avanza hitos orgánicamente."""
        if not self.active_plan or self.active_plan.status != "active":
            return None
        ms = self.active_plan.current_milestone()
        if not ms:
            self.active_plan.status = "completed"
            return None
        act = ms.is_ready_for_next_action()
        if not act:
            ms.mark_completed_if_done()
            return None

        act.completed = True
        ms_done = ms.mark_completed_if_done()
        plan_done = all(m.completed for m in self.active_plan.milestones)
        if plan_done:
            self.active_plan.status = "completed"
            self.completed_goals_count += 1
        return {
            "action_id": act.id,
            "action_description": act.description,
            "target": act.target,
            "milestone_title": ms.title,
            "milestone_completed": ms_done,
            "plan_completed": plan_done,
            "plan_title": self.active_plan.goal_title,
        }

    def on_task_failure(self, failed_action: AtomicAction, reason: str,
                        agent_memory) -> Dict[str, Any]:
        """Bucle de auto-corrección reflexiva ante fallos de ejecución."""
        failed_action.failed = True
        failed_action.failure_reason = reason

        self.failure_history.append({
            "action_id": failed_action.id,
            "description": failed_action.description,
            "reason": reason,
            "timestamp": time.time()
        })
        if len(self.failure_history) > 100:
            self.failure_history = self.failure_history[-100:]

        lesson = f"Intento fallido en '{failed_action.description}': {reason}. Se requiere paso previo de mitigación."
        agent_memory.add_memory(
            content=lesson,
            importance=0.88,
            valence=-0.35,
            provenance='direct_experience',
            source='self',
            keywords=['fallo', 'aprendizaje', 'curriculo', failed_action.target]
        )

        cur_ms = self.active_plan.current_milestone() if self.active_plan else None
        correction_action = None
        if cur_ms:
            correction_action = AtomicAction(
                id=f"corr_{failed_action.id}_{len(self.failure_history)}",
                description=f"Preparación correctiva: resolver '{reason}' antes de reintentar",
                action_type="prepare",
                target=failed_action.target
            )
            failed_action.failed = False
            cur_ms.actions.insert(0, correction_action)

        return {
            "status": "adapted",
            "lesson": lesson,
            "corrective_action": correction_action.description if correction_action else "Plan general reestructurado"
        }
