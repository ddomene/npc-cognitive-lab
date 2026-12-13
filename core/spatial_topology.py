"""
Módulo de Topología Espacial, Red de Conexión de Biomas y Rutas (`core/spatial_topology.py`).

Modela cualquier mundo o sociedad como un grafo espacial dinámico de `1..N` Biomas y `0..E` Pasos
transitables cargados desde paquetes declarativos en `worlds/<world_id>/biomes.json` (sin
recuentos fijos ni dependencias rígidas a Aethelgard):
1. Nodos de Bioma (`BiomeNode`) con coordenadas 2D, terreno, microclimas, refugios y ocio.
2. Pasos y Caminos inter-bioma (`SpatialPass`) con reglas físicas de transitabilidad por clima.
3. Algoritmo BFS sobre el grafo activo del mundo (`ws.topology`) para rutas seguras y refugios.
4. Compatibilidad retroactiva: las llamadas sobre la clase (`SpatialTopologyNetwork.BIOMES`,
   `SpatialTopologyNetwork.find_travel_route(...)`) operan sobre el catálogo por defecto cargado
   dinámicamente desde `worlds/aethelgard_oakhaven_1200/biomes.json`.
"""
from dataclasses import dataclass, field
from typing import Any, Dict, List, Optional, Tuple

from core.world_loader import WORLDS_DIR, load_world_package


@dataclass
class BiomeNode:
    id: str
    name: str
    short_name: str
    icon: str
    coords_2d: Dict[str, int]
    color: str
    description: str
    refuge_location_id: str
    refuge_name: str
    terrain_type: str
    leisure_location_id: Optional[str] = None
    bioma: str = ""
    temperature_offset: float = 0.0
    initial_weather: str = "despejado"
    climate_weights: Dict[str, int] = field(default_factory=lambda: {
        "despejado": 35, "parcial_nublado": 30, "nublado": 15, "lluvia_suave": 15, "tormenta": 5
    })
    neighbors: List[str] = field(default_factory=list)

    @classmethod
    def from_any(cls, raw: Any) -> "BiomeNode":
        if isinstance(raw, cls):
            return raw
        if isinstance(raw, dict):
            return cls(
                id=raw["id"],
                name=raw.get("name", raw["id"]),
                short_name=raw.get("short_name", raw.get("name", raw["id"])),
                icon=raw.get("icon", "🗺️"),
                coords_2d=dict(raw.get("coords_2d") or {"x": 450, "y": 320}),
                color=raw.get("color", "#10b981"),
                description=raw.get("description", ""),
                refuge_location_id=raw.get("refuge_location_id", ""),
                refuge_name=raw.get("refuge_name", raw.get("name", "")),
                terrain_type=raw.get("terrain_type", "valle"),
                leisure_location_id=raw.get("leisure_location_id"),
                bioma=raw.get("bioma", ""),
                temperature_offset=float(raw.get("temperature_offset", 0.0)),
                initial_weather=raw.get("initial_weather", "despejado"),
                climate_weights=dict(raw.get("climate_weights") or {
                    "despejado": 35, "parcial_nublado": 30, "nublado": 15, "lluvia_suave": 15, "tormenta": 5
                }),
                neighbors=list(raw.get("neighbors") or []),
            )
        # BiomeSpec u objeto con atributos equivalentes
        return cls(
            id=raw.id,
            name=getattr(raw, "name", raw.id),
            short_name=getattr(raw, "short_name", getattr(raw, "name", raw.id)),
            icon=getattr(raw, "icon", "🗺️"),
            coords_2d=dict(getattr(raw, "coords_2d", None) or {"x": 450, "y": 320}),
            color=getattr(raw, "color", "#10b981"),
            description=getattr(raw, "description", ""),
            refuge_location_id=getattr(raw, "refuge_location_id", ""),
            refuge_name=getattr(raw, "refuge_name", getattr(raw, "name", "")),
            terrain_type=getattr(raw, "terrain_type", "valle"),
            leisure_location_id=getattr(raw, "leisure_location_id", None),
            bioma=getattr(raw, "bioma", ""),
            temperature_offset=float(getattr(raw, "temperature_offset", 0.0)),
            initial_weather=getattr(raw, "initial_weather", "despejado"),
            climate_weights=dict(getattr(raw, "climate_weights", None) or {
                "despejado": 35, "parcial_nublado": 30, "nublado": 15, "lluvia_suave": 15, "tormenta": 5
            }),
            neighbors=list(getattr(raw, "neighbors", None) or []),
        )


@dataclass
class SpatialPass:
    id: str
    from_biome: str
    to_biome: str
    name: str
    pass_type: str        # 'road', 'high_mountain_pass', 'forest_trail', 'wetland_ford', 'maritime_channel', 'mine_shaft'
    distance_km: float
    blocked_by: List[str] # Lista de IDs de clima que cierran el paso: ['nieve', 'tormenta', 'viento_fuerte', 'niebla', 'ola_calor']
    hazard_narrative: str

    @classmethod
    def from_any(cls, raw: Any) -> "SpatialPass":
        if isinstance(raw, cls):
            return raw
        return cls(
            id=raw["id"],
            from_biome=raw["from_biome"],
            to_biome=raw["to_biome"],
            name=raw.get("name", f"{raw['from_biome']} — {raw['to_biome']}"),
            pass_type=raw.get("pass_type", "road"),
            distance_km=float(raw.get("distance_km", 4.0)),
            blocked_by=list(raw.get("blocked_by") or ["tormenta"]),
            hazard_narrative=raw.get(
                "hazard_narrative",
                "Condiciones meteorológicas severas cortan temporalmente el paso.",
            ),
        )


def _derive_passes_from_neighbors(biomes: Dict[str, BiomeNode]) -> List[SpatialPass]:
    """Deriva pasos bidireccionales automáticamente a partir de `BiomeNode.neighbors`."""
    passes: List[SpatialPass] = []
    seen = set()
    for bid, bnode in biomes.items():
        for nb in bnode.neighbors:
            if nb not in biomes or nb == bid:
                continue
            edge = tuple(sorted((bid, nb)))
            if edge in seen:
                continue
            seen.add(edge)
            a_node, b_node = biomes[edge[0]], biomes[edge[1]]
            passes.append(
                SpatialPass(
                    id=f"pass_{edge[0]}_{edge[1]}",
                    from_biome=edge[0],
                    to_biome=edge[1],
                    name=f"Ruta {a_node.short_name} — {b_node.short_name}",
                    pass_type="road",
                    distance_km=4.0,
                    blocked_by=["tormenta"],
                    hazard_narrative=f"Temporal severo corta la ruta entre {a_node.name} y {b_node.name}.",
                )
            )
    return passes


class _ClassOrInstanceMethod:
    """Permite invocar los métodos de topología tanto sobre una instancia (`ws.topology`) como sobre la clase."""

    def __init__(self, func):
        self.func = func

    def __get__(self, instance, owner):
        target = instance if instance is not None else owner
        return lambda *args, **kwargs: self.func(target, *args, **kwargs)


def _resolve_graph(target: Any) -> Tuple[Dict[str, BiomeNode], List[SpatialPass], str]:
    if isinstance(target, SpatialTopologyNetwork):
        return target.biomes, target.passes, target.hub_biome_id
    biomes = target.BIOMES
    passes = target.PASSES
    hub = "valle" if "valle" in biomes else (next(iter(biomes.keys())) if biomes else "")
    return biomes, passes, hub


def _load_default_topology_data(world_id: str = "aethelgard_oakhaven_1200",
                                worlds_dir: str = WORLDS_DIR) -> Tuple[Dict[str, BiomeNode], List[SpatialPass]]:
    pkg = load_world_package(world_id, worlds_dir=worlds_dir)
    biomes = {b["id"]: BiomeNode.from_any(b) for b in pkg["biomes"]}
    passes = [SpatialPass.from_any(p) for p in pkg.get("passes", [])]
    if not passes and biomes:
        passes = _derive_passes_from_neighbors(biomes)
    return biomes, passes


class SpatialTopologyNetwork:
    """
    Grafo espacial dinámico de adyacencia de biomas (1..N biomas, 0..E pasos).
    Se instancia por cada mundo/sociedad (`ws.topology`) y mantiene `BIOMES`/`PASSES`
    de clase cargados dinámicamente desde `worlds/aethelgard_oakhaven_1200/biomes.json`
    para retrocompatibilidad completa.
    """

    BIOMES: Dict[str, BiomeNode] = {}
    PASSES: List[SpatialPass] = []

    def __init__(
        self,
        biomes: Optional[Dict[str, BiomeNode]] = None,
        passes: Optional[List[SpatialPass]] = None,
        hub_biome_id: Optional[str] = None,
    ):
        self.biomes: Dict[str, BiomeNode] = (
            {bid: BiomeNode.from_any(b) for bid, b in biomes.items()}
            if biomes is not None
            else dict(self.BIOMES)
        )
        if passes is not None:
            self.passes: List[SpatialPass] = [SpatialPass.from_any(p) for p in passes]
        elif biomes is not None:
            self.passes = _derive_passes_from_neighbors(self.biomes)
        else:
            self.passes = list(self.PASSES)

        # Garantizar que `neighbors` refleje todos los pasos declarados
        for p in self.passes:
            if p.from_biome in self.biomes and p.to_biome in self.biomes:
                if p.to_biome not in self.biomes[p.from_biome].neighbors:
                    self.biomes[p.from_biome].neighbors.append(p.to_biome)
                if p.from_biome not in self.biomes[p.to_biome].neighbors:
                    self.biomes[p.to_biome].neighbors.append(p.from_biome)

        if hub_biome_id and hub_biome_id in self.biomes:
            self.hub_biome_id = hub_biome_id
        elif "valle" in self.biomes:
            self.hub_biome_id = "valle"
        elif self.biomes:
            self.hub_biome_id = next(iter(self.biomes.keys()))
        else:
            self.hub_biome_id = ""

    @classmethod
    def from_world_package(cls, pkg: Dict[str, Any]) -> "SpatialTopologyNetwork":
        biomes = {b["id"]: BiomeNode.from_any(b) for b in (pkg.get("biomes") or [])}
        passes = [SpatialPass.from_any(p) for p in (pkg.get("passes") or [])]
        if not passes and biomes:
            passes = _derive_passes_from_neighbors(biomes)
        return cls(biomes=biomes, passes=passes, hub_biome_id=pkg.get("hub_biome_id"))

    @classmethod
    def from_biomes_dict(
        cls,
        biomes_dict: Dict[str, Any],
        passes_raw: Optional[List[Any]] = None,
        hub_biome_id: Optional[str] = None,
    ) -> "SpatialTopologyNetwork":
        biomes = {bid: BiomeNode.from_any(b) for bid, b in biomes_dict.items()}
        passes = [SpatialPass.from_any(p) for p in passes_raw] if passes_raw else _derive_passes_from_neighbors(biomes)
        return cls(biomes=biomes, passes=passes, hub_biome_id=hub_biome_id)

    @classmethod
    def from_scenario(cls, scenario: Any) -> "SpatialTopologyNetwork":
        """Construye la topología espacial exacta de un `Scenario` sin asumir recuentos fijos."""
        raw_biomes = getattr(scenario, "biomes", None) or {}
        raw_passes = getattr(scenario, "passes", None) or []
        hub = getattr(scenario, "hub_biome_id", None)
        if raw_biomes:
            return cls.from_biomes_dict(raw_biomes, passes_raw=raw_passes or None, hub_biome_id=hub)
        # Fallback si un test instanció Scenario vacío con use_default_aethelgard_catalog=True
        return cls(biomes=dict(cls.BIOMES), passes=list(cls.PASSES), hub_biome_id=hub or "valle")

    def add_biome(self, biome: Any, new_passes: Optional[List[Any]] = None) -> BiomeNode:
        """Permite expandir dinámicamente el número de biomas y pasos en tiempo de ejecución."""
        node = BiomeNode.from_any(biome)
        self.biomes[node.id] = node
        if not self.hub_biome_id:
            self.hub_biome_id = node.id
        existing_edges = {tuple(sorted((p.from_biome, p.to_biome))) for p in self.passes}
        for rp in (new_passes or []):
            sp = SpatialPass.from_any(rp)
            edge = tuple(sorted((sp.from_biome, sp.to_biome)))
            if edge not in existing_edges:
                self.passes.append(sp)
                existing_edges.add(edge)
        for nb in list(node.neighbors):
            if nb in self.biomes and nb != node.id:
                edge = tuple(sorted((node.id, nb)))
                if edge not in existing_edges:
                    nb_node = self.biomes[nb]
                    self.passes.append(
                        SpatialPass(
                            id=f"pass_{edge[0]}_{edge[1]}",
                            from_biome=edge[0],
                            to_biome=edge[1],
                            name=f"Ruta {node.short_name} — {nb_node.short_name}",
                            pass_type="road",
                            distance_km=4.0,
                            blocked_by=["tormenta"],
                            hazard_narrative=f"Temporal severo corta el paso entre {node.name} y {nb_node.name}.",
                        )
                    )
                    existing_edges.add(edge)
                if node.id not in self.biomes[nb].neighbors:
                    self.biomes[nb].neighbors.append(node.id)
        return node

    @_ClassOrInstanceMethod
    def get_biome(target, biome_id: str) -> Optional[BiomeNode]:
        biomes, _, _ = _resolve_graph(target)
        return biomes.get(biome_id)

    @_ClassOrInstanceMethod
    def get_refuge(target, biome_id: str) -> Tuple[Optional[str], str]:
        biomes, _, hub = _resolve_graph(target)
        node = biomes.get(biome_id) or biomes.get(hub)
        if node is None:
            return None, biome_id
        return (node.refuge_location_id or None), (node.refuge_name or node.name)

    @_ClassOrInstanceMethod
    def get_leisure_spot(target, biome_id: str) -> Optional[str]:
        biomes, _, hub = _resolve_graph(target)
        node = biomes.get(biome_id) or biomes.get(hub)
        if node is None:
            return None
        return node.leisure_location_id or node.refuge_location_id or None

    @_ClassOrInstanceMethod
    def get_pass_between(target, biome_a: str, biome_b: str) -> Optional[SpatialPass]:
        """Encuentra el paso que conecta directamente dos biomas adyacentes."""
        _, passes, _ = _resolve_graph(target)
        for p in passes:
            if (p.from_biome == biome_a and p.to_biome == biome_b) or (
                p.from_biome == biome_b and p.to_biome == biome_a
            ):
                return p
        return None

    @_ClassOrInstanceMethod
    def get_adjacent_biomes(target, biome_id: str) -> List[str]:
        """Devuelve la lista de biomas vecinos conectados con carreteras o pasos."""
        biomes, passes, _ = _resolve_graph(target)
        neighbors = set()
        for p in passes:
            if p.from_biome == biome_id:
                neighbors.add(p.to_biome)
            elif p.to_biome == biome_id:
                neighbors.add(p.from_biome)
        node = biomes.get(biome_id)
        if node and not neighbors and node.neighbors:
            neighbors.update(nb for nb in node.neighbors if nb in biomes and nb != biome_id)
        return list(neighbors)

    @staticmethod
    def check_pass_transit(sp_pass: SpatialPass, weather_a: str, weather_b: str) -> Tuple[bool, Optional[str]]:
        """
        Determina si un paso específico está transitable o cerrado por temporal.
        Devuelve `(is_open: bool, reason: Optional[str])`.
        """
        for bad_weather in sp_pass.blocked_by:
            if weather_a == bad_weather or weather_b == bad_weather:
                return False, f"El paso '{sp_pass.name}' está INTRANSITABLE debido a {bad_weather} ({sp_pass.hazard_narrative})"
        return True, None

    @_ClassOrInstanceMethod
    def evaluate_transit_matrix(target, biome_weathers: Dict[str, str]) -> Dict[str, Any]:
        return target.evaluate_all_passes(biome_weathers)

    @_ClassOrInstanceMethod
    def evaluate_all_passes(target, biome_weathers: Dict[str, str]) -> Dict[str, Any]:
        """
        Calcula el estado en tiempo real de todos los pasos entre biomas del grafo activo.
        Devuelve el grafo con el estado de cada camino (abierto / cortado).
        """
        biomes, passes, _ = _resolve_graph(target)
        passes_status = []
        blocked_passes_count = 0

        for p in passes:
            if p.from_biome not in biomes or p.to_biome not in biomes:
                continue
            w_a = biome_weathers.get(p.from_biome, "despejado")
            w_b = biome_weathers.get(p.to_biome, "despejado")
            is_open, block_reason = SpatialTopologyNetwork.check_pass_transit(p, w_a, w_b)

            if not is_open:
                blocked_passes_count += 1

            passes_status.append({
                "id": p.id,
                "name": p.name,
                "from_biome": p.from_biome,
                "to_biome": p.to_biome,
                "from_coords": biomes[p.from_biome].coords_2d,
                "to_coords": biomes[p.to_biome].coords_2d,
                "pass_type": p.pass_type,
                "distance_km": p.distance_km,
                "is_open": is_open,
                "status": "open" if is_open else "blocked",
                "block_reason": block_reason,
                "weather_a": w_a,
                "weather_b": w_b,
            })

        total = len(passes_status)
        return {
            "total_passes": total,
            "open_passes": total - blocked_passes_count,
            "blocked_passes": blocked_passes_count,
            "passes": passes_status,
        }

    @_ClassOrInstanceMethod
    def find_travel_route(
        target,
        from_biome: str,
        to_biome: str,
        biome_weathers: Dict[str, str],
        weather_resilience: float = 0.0,
    ) -> Dict[str, Any]:
        """
        Determina si un NPC o jugador puede viajar entre dos biomas dentro del grafo activo.
        Si `from_biome == to_biome`, el movimiento local DENTRO del bioma está SIEMPRE permitido.
        Si `weather_resilience >= 0.70`, la infraestructura supera temporales ordinarios.
        """
        biomes, passes, hub = _resolve_graph(target)

        if from_biome == to_biome:
            return {
                "can_travel": True,
                "is_local": True,
                "route": [from_biome],
                "message": "Desplazamiento local permitido dentro del mismo bioma.",
            }

        if weather_resilience >= 0.70:
            return {
                "can_travel": True,
                "is_local": False,
                "infrastructure_resilient": True,
                "route": [from_biome, to_biome],
                "steps_count": 1,
                "message": f"Tránsito garantizado por infraestructura de alta resiliencia climática ({int(weather_resilience * 100)}%).",
            }

        # Si alguno de los biomas no figura en este grafo, evaluar ambos extremos con seguridad
        if from_biome not in biomes or to_biome not in biomes:
            w_from = biome_weathers.get(from_biome, "despejado")
            w_to = biome_weathers.get(to_biome, "despejado")
            if w_from == "tormenta" and w_to == "tormenta":
                return {
                    "can_travel": False,
                    "is_local": False,
                    "route": None,
                    "blocked_reason": "Tormenta severa simultánea en origen y destino.",
                    "recommended_refuge_id": None,
                    "recommended_refuge_name": from_biome,
                    "message": "⛔ VIAJE IMPOSIBLE: Tormenta severa simultánea en origen y destino.",
                }
            return {
                "can_travel": True,
                "is_local": False,
                "route": [from_biome, to_biome],
                "steps_count": 1,
                "message": f"Ruta despejada entre {from_biome} y {to_biome}.",
            }

        # Búsqueda en anchura (BFS) del camino más corto con pasos abiertos en el grafo activo
        queue = [[from_biome]]
        visited = {from_biome}
        blocked_exits = []

        while queue:
            path = queue.pop(0)
            current = path[-1]

            if current == to_biome:
                return {
                    "can_travel": True,
                    "is_local": False,
                    "route": path,
                    "steps_count": len(path) - 1,
                    "message": f"Ruta despejada a través de: {' ➔ '.join([biomes[b].name for b in path])}",
                }

            for neighbor in target.get_adjacent_biomes(current):
                sp_pass = target.get_pass_between(current, neighbor)
                if not sp_pass:
                    continue

                w_curr = biome_weathers.get(current, "despejado")
                w_next = biome_weathers.get(neighbor, "despejado")
                is_open, reason = SpatialTopologyNetwork.check_pass_transit(sp_pass, w_curr, w_next)

                if is_open:
                    if neighbor not in visited:
                        visited.add(neighbor)
                        queue.append(path + [neighbor])
                else:
                    blocked_exits.append({
                        "pass_name": sp_pass.name,
                        "from_biome": current,
                        "target_biome": neighbor,
                        "reason": reason,
                    })

        # Si no hay camino abierto, devolver el refugio recomendado del bioma actual (o del hub activo)
        fallback_node = biomes.get(from_biome) or biomes.get(hub)
        refuge_id = fallback_node.refuge_location_id if fallback_node else None
        refuge_name = fallback_node.refuge_name if fallback_node else from_biome

        primary_reason = (
            blocked_exits[0]["reason"]
            if blocked_exits
            else "No existe una ruta transitable abierta entre los biomas seleccionados."
        )
        return {
            "can_travel": False,
            "is_local": False,
            "route": None,
            "blocked_reason": primary_reason,
            "blocked_exits": blocked_exits,
            "recommended_refuge_id": refuge_id,
            "recommended_refuge_name": refuge_name,
            "message": f"⛔ VIAJE IMPOSIBLE: {primary_reason} Se aconseja tomar refugio en '{refuge_name}'.",
        }


# Inicializar el catálogo de clase por defecto desde `worlds/aethelgard_oakhaven_1200/biomes.json`
SpatialTopologyNetwork.BIOMES, SpatialTopologyNetwork.PASSES = _load_default_topology_data()
