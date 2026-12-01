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
                                             unlocked_autonomy: bool) -> HierarchicalPlan:
        """Sintetiza un plan jerárquico concreto a partir de los sueños y el oficio en Aethelgard."""
        ms_list = []

        if unlocked_autonomy or "libre" in dream.lower() or "autonom" in dream.lower():
            plan_title = "Despertar de Agencia y Defensa de Aethelgard"
            purpose = "Investigar las anomalías del valle, tejer alianzas conscientes y proteger la libertad de los vecinos."

            m1 = Milestone(
                id="ms_1_observacion",
                title="Documentar patrones anómalos en la comarca",
                description="Recorrer la plaza, la taberna y la cantera de Peña Gris contrastando hechos y rumores.",
                actions=[
                    AtomicAction(id="act_1_1", description="Observar los movimientos de la guardia en la Plaza Mayor", action_type="observe", target="plaza_valle"),
                    AtomicAction(id="act_1_2", description="Contrastar noticias con los vecinos en Taberna El Roble", action_type="talk", target="Valia")
                ]
            )
            m2 = Milestone(
                id="ms_2_alianzas",
                title="Forjar una red solidaria entre gremios",
                description="Acordar apoyo mutuo con artesanos y cronistas frente a presiones especulativas.",
                actions=[
                    AtomicAction(id="act_2_1", description="Acudir a la tahona de Bruno para revisar reservas de grano", action_type="move", target="panaderia_bruno"),
                    AtomicAction(id="act_2_2", description="Proponer un pacto de cooperación a los artesanos del valle", action_type="talk", target="Bruno")
                ]
            )
            ms_list = [m1, m2]

        elif "pan" in role.lower() or "horno" in dream.lower():
            plan_title = "Preservación del Patrimonio Artesanal de la Tahona"
            purpose = "Asegurar harina limpia y leña seca de roble, producir hornadas de calidad y transmitir el oficio."

            m1 = Milestone(
                id="ms_pan_1",
                title="Verificar masa madre y materias primas",
                description="Comprobar fermentación natural y existencias de harina de fuerza.",
                actions=[
                    AtomicAction(id="act_p1", description="Revisar el cultivo de masa madre en el obrador", action_type="physical_use", target="cultivo_masa_madre"),
                    AtomicAction(id="act_p2", description="Comprobar reservas de harina y leña de roble", action_type="observe", target="despensa_tahona")
                ]
            )
            m2 = Milestone(
                id="ms_pan_2",
                title="Capacitar aprendices y sostener el abasto del valle",
                description="Enseñar el amasado tradicional y cumplir los pedidos de la posada.",
                actions=[
                    AtomicAction(id="act_p3", description="Explicar el reposo lento de 24 horas al aprendiz", action_type="talk", target="Marta"),
                    AtomicAction(id="act_p4", description="Hornear hogazas de centeno con leña seca", action_type="physical_use", target="horno_lena")
                ]
            )
            ms_list = [m1, m2]

        else:
            plan_title = f"Maestría de Oficio y Prosperidad de {self.agent_name}"
            purpose = f"Consolidar la labor de {role}, asegurar recursos y fortalecer lazos vecinales en Aethelgard."
            m1 = Milestone(
                id="ms_gen_1",
                title="Abastecimiento y acuerdos comunitarios",
                description="Evaluar existencias personales y coordinarse con vecinos del bioma.",
                actions=[
                    AtomicAction(id="act_g1", description="Revisar inventario, herramientas y monedas de plata", action_type="observe", target="inventario"),
                    AtomicAction(id="act_g2", description="Dialogar sobre comercio justo y novedades de la comarca", action_type="talk", target="vecino_cercano")
                ]
            )
            ms_list = [m1]

        self.active_plan = HierarchicalPlan(
            goal_title=plan_title,
            high_level_purpose=purpose,
            milestones=ms_list
        )
        return self.active_plan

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
