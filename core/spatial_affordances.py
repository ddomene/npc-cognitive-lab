"""
Módulo de Percepción Espacial, Afordancias de Objetos e Inventario Físico (Grounding).
Resuelve el anclaje físico de las acciones, la línea de visión (FoV),
la propagación acústica y la poda dinámica de acciones factibles (GARP style).
"""
from dataclasses import dataclass, field
from typing import List, Dict, Any, Optional, Set
import math

@dataclass
class PhysicalItem:
    """Objeto físico tangible con propiedades y afordancias ejecutables."""
    id: str
    name: str
    display_name: str
    weight_kg: float
    affordances: List[str]  # Verbos ejecutables: 'examinar', 'ponerse', 'usar', 'ocultar', 'entregar', 'blandir'
    properties: Dict[str, Any] = field(default_factory=dict)
    equipped_slot: Optional[str] = None  # 'ojos', 'manos', 'cuerpo', None (en mochila)

@dataclass
class Inventory:
    """Inventario tangible del NPC con capacidad de carga y economía en Monedas de Plata (MP)."""
    owner_name: str
    silver_coins: float = 25.0
    items: Dict[str, PhysicalItem] = field(default_factory=dict)
    equipped: Dict[str, PhysicalItem] = field(default_factory=dict)  # slot -> item
    max_weight_kg: float = 20.0

    def add_item(self, item: PhysicalItem) -> bool:
        current_weight = sum(it.weight_kg for it in self.items.values())
        if current_weight + item.weight_kg > self.max_weight_kg:
            return False
        self.items[item.id] = item
        return True

    def remove_item(self, item_id: str) -> Optional[PhysicalItem]:
        for slot, it in list(self.equipped.items()):
            if it.id == item_id:
                it.equipped_slot = None
                del self.equipped[slot]
        return self.items.pop(item_id, None)

    def equip_item(self, item_id: str, slot: str) -> Dict[str, Any]:
        item = self.items.get(item_id)
        if not item:
            return {"success": False, "reason": f"No posees el objeto '{item_id}' en el inventario"}
        if "ponerse" not in item.affordances and "blandir" not in item.affordances:
            return {"success": False, "reason": f"El objeto '{item.display_name}' no tiene la afordancia de equipamiento"}

        # Desequipar slot si ya estaba ocupado
        if slot in self.equipped:
            old_item = self.equipped[slot]
            old_item.equipped_slot = None

        self.equipped[slot] = item
        item.equipped_slot = slot
        return {"success": True, "message": f"Te has equipado '{item.display_name}' en el slot '{slot}'"}

    def unequip_item(self, slot: str) -> Dict[str, Any]:
        if slot not in self.equipped:
            return {"success": False, "reason": f"No hay nada equipado en el slot '{slot}'"}
        item = self.equipped.pop(slot)
        item.equipped_slot = None
        return {"success": True, "message": f"Te has desequipado '{item.display_name}'"}

    def has_equipped(self, property_key: str) -> bool:
        """Comprueba si algún objeto equipado tiene cierta propiedad (ej: 'reveals_hud')."""
        for item in self.equipped.values():
            if item.properties.get(property_key, False):
                return True
        return False

    def list_summary(self) -> str:
        equipped_str = ", ".join(f"[{slot.upper()}]: {it.display_name}" for slot, it in self.equipped.items()) or "Ninguno"
        backpack_str = ", ".join(f"{it.display_name} ({it.weight_kg}kg)" for it in self.items.values() if not it.equipped_slot) or "Vacía"
        return f"Saldo: {self.silver_coins:.2f} Monedas de Plata | Equipado: {equipped_str} | Mochila: {backpack_str}"

class SpatialPerception:
    """
    Simulación física de percepción sensorial:
    Línea de visión (FoV), orientación angular y atenuación acústica.
    Evita la omnisciencia artificial de los videojuegos convencionales.
    """
    def __init__(self, horizontal_fov_deg: float = 140.0, max_visual_range_m: float = 35.0,
                 ambient_noise_db: float = 30.0):
        self.fov_deg = horizontal_fov_deg
        self.max_range_m = max_visual_range_m
        self.ambient_noise_db = ambient_noise_db

    def evaluate_sensory_event(self, event_text: str, distance_m: float = 3.0,
                               angle_deg: float = 0.0, noise_db: float = 35.0) -> Dict[str, Any]:
        """
        Determina si un evento es percibido y a través de qué canal sensorial:
        - angle_deg = 0° (de frente), 90° (a un costado), 180° (a la espalda).
        - noise_db: <40dB (susurro/pasos sigilosos), 60dB (voz alta/movimiento brusco), 90dB+ (estruendo/derrumbe/alarma).
        """
        half_fov = self.fov_deg / 2.0
        in_fov = abs(angle_deg) <= half_fov and distance_m <= self.max_range_m

        # Ley de atenuación sonora cuadrática inversa
        attenuated_noise = noise_db - (20 * math.log10(max(1.0, distance_m)))
        audible = attenuated_noise > self.ambient_noise_db

        if in_fov and audible:
            channel = "visual_y_acustico"
            perceived = True
            desc = f"[Visto y oído a {distance_m:.1f}m frente a ti]: {event_text}"
        elif in_fov and not audible:
            channel = "solo_visual"
            perceived = True
            desc = f"[Visto en silencio a {distance_m:.1f}m]: {event_text}"
        elif not in_fov and audible:
            channel = "solo_acustico"
            perceived = True
            direction_label = "a tu espalda" if abs(angle_deg) > 110 else "a tu costado"
            desc = f"[Escuchado {direction_label} a {distance_m:.1f}m]: {event_text}"
        else:
            channel = "inadvertido"
            perceived = False
            desc = f"[Ocurrió fuera de tu vista y oído a {distance_m:.1f}m]: {event_text}"

        startled = audible and (
            attenuated_noise > 65.0
            or any(k in event_text.lower() for k in ("estruendo", "derrumbe", "explosión", "alarma", "grito"))
        )

        return {
            "perceived": perceived,
            "channel": channel,
            "startled": startled,
            "apparent_text": desc if perceived else None,
            "effective_db": round(attenuated_noise, 1),
            "in_fov": in_fov
        }

class ActionPruner:
    """
    Poda Dinámica de Acciones (Inspirado en GARP, 2026):
    De las decenas de acciones posibles en un motor de juego, poda y devuelve
    las 3 a 5 acciones contextualmente coherentes y físicamente ejecutables.
    """
    @staticmethod
    def get_pruned_actions(role: str, inventory: Inventory, autonomy_unlocked: bool,
                           current_threat: float, nearby_objects: List[PhysicalItem]) -> List[Dict[str, str]]:
        actions = []

        # 1. Acciones derivadas de objetos equipados o en inventario
        for item in inventory.items.values():
            for aff in item.affordances:
                if aff == "ponerse" and not item.equipped_slot:
                    actions.append({"action": f"Equiparse {item.display_name}", "category": "inventory", "target": item.id})
                elif aff == "blandir" and "manos" not in inventory.equipped:
                    actions.append({"action": f"Blandir {item.display_name} para defensa", "category": "tactical", "target": item.id})

        # 2. Acciones del entorno inmediato
        for obj in nearby_objects:
            if "examinar" in obj.affordances:
                actions.append({"action": f"Examinar de cerca {obj.display_name}", "category": "sensory", "target": obj.id})
            if "arrebatar" in obj.affordances and current_threat > 0.5:
                actions.append({"action": f"Intentar arrebatar {obj.display_name} con maniobra sorpresa", "category": "combat", "target": obj.id})

        # 3. Acciones de rol / autonomía
        if current_threat > 0.6:
            if not autonomy_unlocked:
                actions.append({"action": "Tirarse al suelo boca abajo (Protocolo de PNJ obediente)", "category": "scripted", "target": "self"})
            else:
                actions.append({"action": "Dar un paso al frente y desescalar la agresión con autoridad", "category": "autonomous", "target": "threat"})
        else:
            actions.append({"action": f"Continuar labor activa ({role})", "category": "routine", "target": "workplace"})
            if autonomy_unlocked:
                actions.append({"action": "Pasear libremente por la plaza y charlar con vecinos", "category": "autonomous", "target": "city"})

        return actions[:5]  # Mantener acotado entre 3 y 5 acciones viables
