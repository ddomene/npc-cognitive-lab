"""
Módulo de Planificación Jerárquica de Tareas (HTN) y Auto-Currículo (Inspirado en Voyager).
Permite descomponer anhelos existenciales abstractos en planes de acción computables
con precondiciones, pasos atómicos, detección de fallos y aprendizaje autorreflexivo.
"""
from dataclasses import dataclass, field
from typing import List, Dict, Any, Optional
import time

@dataclass
class AtomicAction:
    """Acción atómica ejecutable en el mundo del juego."""
    id: str
    description: str
    action_type: str  # 'physical_use', 'talk', 'move', 'observe', 'acquire'
    target: str
    preconditions: Dict[str, Any] = field(default_factory=dict)  # Ej: {'has_item': 'gafas_de_sol', 'near': 'banco'}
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
    """Plan jerárquico completo derivado de un anhelo existencial."""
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
    Motor de auto-currículo (tipo Voyager):
    Genera tareas adecuadas al nivel del agente, monitorea la ejecución,
    detecta causas de fallos y sintetiza adaptaciones procedimentales.
    """
    def __init__(self, agent_name: str):
        self.agent_name = agent_name
        self.active_plan: Optional[HierarchicalPlan] = None
        self.failure_history: List[Dict[str, Any]] = []
        self.completed_goals_count: int = 0

    def generate_plan_from_existential_dream(self, dream: str, role: str,
                                             unlocked_autonomy: bool) -> HierarchicalPlan:
        """
        Sintetiza un plan jerárquico concreto a partir de los sueños y el rol.
        """
        ms_list = []

        if "gafas" in dream.lower() or "libre" in dream.lower() or unlocked_autonomy:
            plan_title = "Ruptura del Bucle: Obtención de Agencia y Visión Real"
            purpose = "Conseguir las gafas de los jugadores para percibir las mecánicas ocultas de Free City y proteger a la gente."

            # Hito 1: Preparación y observación
            m1 = Milestone(
                id="ms_1_observacion",
                title="Monitorear el patrón de asaltos y jugadores armados",
                description="Identificar cuándo entra un jugador con gafas de sol al banco sin entrar en pánico fóbico.",
                actions=[
                    AtomicAction(id="act_1_1", description="Superar el reflejo de sumisión pasiva ante armas", action_type="observe", target="puerta_del_banco", preconditions={'calm_arousal': True}),
                    AtomicAction(id="act_1_2", description="Localizar a un portador de gafas de sol", action_type="observe", target="jugador_con_gafas")
                ]
            )

            # Hito 2: Adquisición táctica no letal
            m2 = Milestone(
                id="ms_2_adquisicion",
                title="Desarmar o negociar para obtener las gafas de sol",
                description="Aprovechar que el asaltante me subestima como cajero inofensivo para arrebatarle las gafas.",
                actions=[
                    AtomicAction(id="act_2_1", description="Aproximarse fingiendo sumisión", action_type="move", target="asaltante", preconditions={'near': 'mostrador'}),
                    AtomicAction(id="act_2_2", description="Quitarle las gafas de sol mediante una maniobra rápida", action_type="physical_use", target="gafas_de_sol_de_jugador"),
                    AtomicAction(id="act_2_3", description="Equiparse las gafas de sol", action_type="physical_use", target="gafas_de_sol_de_jugador", preconditions={'has_item': 'gafas_de_sol_de_jugador'})
                ]
            )

            # Hito 3: Despliegue de libre albedrío
            m3 = Milestone(
                id="ms_3_libertad",
                title="Ayudar a los ciudadanos y forjar una sociedad justa",
                description="Utilizar las nuevas capacidades para neutralizar el crimen y apoyar al gremio de trabajadores.",
                actions=[
                    AtomicAction(id="act_3_1", description="Explicar a Buddy y a Marta que somos libres", action_type="talk", target="Buddy"),
                    AtomicAction(id="act_3_2", description="Comprar un café con canela y elegir libremente qué hacer hoy", action_type="talk", target="cafeteria")
                ]
            )
            ms_list = [m1, m2, m3]

        elif "pan" in role.lower() or "horno" in dream.lower():
            plan_title = "Preservación del Patrimonio Artesanal y Autonomía Alimentaria"
            purpose = "Asegurar harina de calidad sin pesticidas, crear la hornada maestra y enseñar el oficio a la siguiente generación."

            m1 = Milestone(
                id="ms_pan_1",
                title="Inspeccionar la masa madre y materias primas",
                description="Verificar fermentación natural y rechazar suministros químicos.",
                actions=[
                    AtomicAction(id="act_p1", description="Comprobar fermentación salvaje en el sótano", action_type="physical_use", target="cultivo_masa_madre"),
                    AtomicAction(id="act_p2", description="Revisar sacos de harina en busca de sellos industriales", action_type="observe", target="saco_harina")
                ]
            )
            m2 = Milestone(
                id="ms_pan_2",
                title="Capacitar a Marta en el amasado tradicional",
                description="Transferir el conocimiento del volumen II del Tratado de Tahonas.",
                actions=[
                    AtomicAction(id="act_p3", description="Explicar el reposo de 24h a temperatura fresca", action_type="talk", target="Marta"),
                    AtomicAction(id="act_p4", description="Realizar horneado con vapor a leña", action_type="physical_use", target="horno_de_lena")
                ]
            )
            ms_list = [m1, m2]

        else:
            plan_title = f"Optimización Existencial y Trascendencia de {self.agent_name}"
            purpose = f"Superar las limitaciones del rol de {role} y conseguir seguridad e influencia social."
            m1 = Milestone(
                id="ms_gen_1",
                title="Explorar oportunidades y alianzas estratégicas",
                description="Contactar a aliados de confianza y evaluar recursos.",
                actions=[
                    AtomicAction(id="act_g1", description="Consultar balance de recursos y posesiones", action_type="observe", target="inventario"),
                    AtomicAction(id="act_g2", description="Iniciar diálogo sobre comercio o ayuda mutua", action_type="talk", target="aliado_cercano")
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
        """
        Bucle de Auto-Corrección Reflexiva (Voyager style):
        Analiza el fallo, añade un hito de contingencia y registra la lección.
        """
        failed_action.failed = True
        failed_action.failure_reason = reason

        record = {
            "action_id": failed_action.id,
            "description": failed_action.description,
            "reason": reason,
            "timestamp": time.time()
        }
        self.failure_history.append(record)

        # Síntesis inductiva de la lección
        lesson = f"Intento fallido en '{failed_action.description}': {reason}. Se requiere paso previo de mitigación."
        agent_memory.add_memory(
            content=lesson,
            importance=0.88,
            valence=-0.35,
            provenance='direct_experience',
            source='self',
            keywords=['fallo', 'aprendizaje', 'currículo', failed_action.target]
        )

        # Insertar acción correctiva previa
        cur_ms = self.active_plan.current_milestone() if self.active_plan else None
        correction_action = None
        if cur_ms:
            correction_action = AtomicAction(
                id=f"corr_{failed_action.id}",
                description=f"Preparación correctiva: Neutralizar obstáculo ({reason}) antes de reintentar",
                action_type="prepare",
                target=failed_action.target
            )
            # Insertar antes de la acción fallida
            failed_action.failed = False  # Reset para reintento tras la corrección
            cur_ms.actions.insert(0, correction_action)

        return {
            "status": "adapted",
            "lesson": lesson,
            "corrective_action": correction_action.description if correction_action else "Plan general reestructurado"
        }
