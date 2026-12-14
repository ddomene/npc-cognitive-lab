"""
Módulo de Mercado y Recursos Escasos de Aethelgard (Resource Market).
Simula oferta, demanda, escasez física de materias primas y fluctuación
dinámica de precios en Monedas de Plata (MP).
"""
from dataclasses import dataclass
from typing import Dict, List, Any, Optional


@dataclass
class MarketCommodity:
    """Bien económico comerciable con stock limitado, elasticidad de precio y procedencia artesanal."""
    id: str
    name: str
    base_price: float
    current_price: float
    total_stock: float       # Cantidad física disponible en el mercado
    daily_consumption: float # Tasa de consumo basal de la población
    min_price: float = 1.0
    max_price: float = 500.0
    producer_npc: Optional[str] = None
    source_skill_id: Optional[str] = None
    category: str = "materia_prima"
    origin_book: Optional[str] = None
    origin_biome: Optional[str] = None

    def update_price_from_scarcity(self):
        """Ajusta el precio dinámicamente según la escasez relativa."""
        scarcity_ratio = max(0.01, self.total_stock) / max(1.0, self.daily_consumption * 3.0)
        if scarcity_ratio < 1.0:
            multiplier = 1.0 + (1.0 - scarcity_ratio) * 2.5
        else:
            multiplier = max(0.5, 1.0 - (scarcity_ratio - 1.0) * 0.15)

        self.current_price = round(max(self.min_price, min(self.max_price, self.base_price * multiplier)), 2)


class CityResourceMarket:
    """Mercado central regional de recursos escasos (multi-época)."""
    def __init__(self, era_package: Optional[Any] = None):
        self.era_name: str = "Aethelgard"
        self.currency_name: str = "Monedas de Plata"
        self.currency_symbol: str = "MP"
        self.staple_commodity_ids: List[str] = ["harina", "trigo"]
        self.commodities: Dict[str, MarketCommodity] = {}
        self.price_history: List[Dict[str, Any]] = []
        self.last_supply_disruptions: List[str] = []
        self.reset_for_era(era_package)

    def set_era_context(self, era_package: Optional[Any] = None):
        """Sincroniza nombre de época, divisa y bienes básicos del mercado sin perder stock ni precios."""
        self.era_package = era_package
        if era_package is None:
            self.era_name = "Aethelgard"
            self.currency_name = "Monedas de Plata"
            self.currency_symbol = "MP"
            self.staple_commodity_ids = ["harina", "trigo"]
            return
        self.era_name = getattr(era_package, "name", None) or "Aethelgard"
        cur = getattr(era_package, "currency", None)
        if cur is not None:
            self.currency_name = getattr(cur, "name", "Monedas de Plata") or "Monedas de Plata"
            self.currency_symbol = getattr(cur, "symbol", "MP") or "MP"
        econ = getattr(era_package, "economy_config", None) or {}
        if econ.get("staple_commodity_ids"):
            self.staple_commodity_ids = list(econ["staple_commodity_ids"])

    def reset_for_era(self, era_package: Optional[Any] = None):
        """Reinicia el mercado con los bienes propios de `era_package` conservando la referencia de objeto."""
        self.set_era_context(era_package)
        self.commodities.clear()
        econ = getattr(era_package, "economy_config", None) or {} if era_package is not None else {}
        base_specs = econ.get("base_commodities")
        if base_specs:
            for item in base_specs:
                bp = float(item.get("base_price", 10.0))
                self.commodities[item["id"]] = MarketCommodity(
                    id=item["id"],
                    name=item["name"],
                    base_price=bp,
                    current_price=bp,
                    total_stock=float(item.get("total_stock", 35.0)),
                    daily_consumption=float(item.get("daily_consumption", 6.0)),
                    origin_biome=item.get("origin_biome"),
                )
        else:
            self.commodities.update({
                "trigo": MarketCommodity(id="trigo", name="Sacos de Trigo de Tierras Altas", base_price=8.0, current_price=8.0, total_stock=50.0, daily_consumption=12.0, origin_biome="granja"),
                "harina": MarketCommodity(id="harina", name="Harina Blanca de Fuerza", base_price=15.0, current_price=15.0, total_stock=30.0, daily_consumption=10.0, origin_biome="granja"),
                "madera_roble": MarketCommodity(id="madera_roble", name="Leña Seca de Roble de Sombraverde", base_price=10.0, current_price=10.0, total_stock=40.0, daily_consumption=8.0, origin_biome="bosque"),
                "herramientas_hierro": MarketCommodity(id="herramientas_hierro", name="Herramientas de Forja y Corte", base_price=45.0, current_price=45.0, total_stock=15.0, daily_consumption=2.0, origin_biome="cantera"),
                "cebada_malta": MarketCommodity(id="cebada_malta", name="Cebada Malteada y Lúpulo del Valle", base_price=12.0, current_price=12.0, total_stock=25.0, daily_consumption=6.0, origin_biome="costa"),
            })
        self.price_history.clear()
        self.last_supply_disruptions.clear()

    def get_commodity(self, comm_id: str) -> Optional[MarketCommodity]:
        return self.commodities.get(comm_id.lower())

    def register_artisan_product(self, comm_id: str, name: str, base_price: float,
                                 initial_stock: float = 4.0,
                                 producer_npc: Optional[str] = None,
                                 source_skill_id: Optional[str] = None,
                                 category: str = "artesania",
                                 origin_book: Optional[str] = None) -> MarketCommodity:
        """Registra o repone en el mercado un producto nuevo derivado de una habilidad aprendida."""
        key = comm_id.strip().lower()
        existing = self.commodities.get(key)
        if existing:
            existing.total_stock = round(existing.total_stock + initial_stock, 2)
            if producer_npc and not existing.producer_npc:
                existing.producer_npc = producer_npc
            if origin_book and not existing.origin_book:
                existing.origin_book = origin_book
            existing.update_price_from_scarcity()
            return existing

        bp = round(max(1.0, float(base_price)), 2)
        comm = MarketCommodity(
            id=key,
            name=name,
            base_price=bp,
            current_price=bp,
            total_stock=round(max(1.0, float(initial_stock)), 2),
            daily_consumption=1.5,
            min_price=max(1.0, round(bp * 0.5, 2)),
            max_price=max(50.0, round(bp * 4.0, 2)),
            producer_npc=producer_npc,
            source_skill_id=source_skill_id,
            category=category,
            origin_book=origin_book,
        )
        comm.update_price_from_scarcity()
        self.commodities[key] = comm
        return comm

    def produce_artisan_batch(self, comm_id: str, quantity: float = 2.0) -> Optional[MarketCommodity]:
        comm = self.get_commodity(comm_id)
        if not comm:
            return None
        comm.total_stock = round(comm.total_stock + max(0.5, float(quantity)), 2)
        comm.update_price_from_scarcity()
        return comm

    def get_products_by_producer(self, npc_name: str) -> List[MarketCommodity]:
        low = npc_name.strip().lower()
        return [c for c in self.commodities.values() if (c.producer_npc or "").lower() == low]

    def simulate_consumption_and_replenishment(self, elapsed_ticks: int = 1,
                                               blocked_biomes: Optional[Any] = None,
                                               tariff_rate: float = 0.05,
                                               flour_subsidy: bool = False,
                                               price_cap_multiplier: Optional[float] = None,
                                               ticks_per_day: int = 96,
                                               population_scale: float = 1.0):
        """
        Simula oferta/demanda diaria adaptada a cualquier época, calendario (`ticks_per_day`) y escala demográfica.
        """
        tpd = max(1.0, float(ticks_per_day))
        day_fraction = max(0.0, float(elapsed_ticks)) / tpd
        pop_mult = max(0.25, min(3.0, float(population_scale)))
        blocked_set = set(blocked_biomes or ())
        staples = set(self.staple_commodity_ids or ("harina", "trigo"))
        tariff_factor = max(0.65, 1.0 - max(0.0, float(tariff_rate) - 0.05) * 1.4)
        disruptions: List[str] = []

        for comm in self.commodities.values():
            if price_cap_multiplier is not None and not comm.producer_npc:
                comm.max_price = max(comm.min_price * 2.0, round(comm.base_price * float(price_cap_multiplier), 2))

            consumed = comm.daily_consumption * pop_mult * day_fraction
            if comm.producer_npc:
                replenished = 0.0
                consumed *= 0.45
            else:
                target_buffer = comm.daily_consumption * 1.6
                if comm.total_stock < target_buffer:
                    price_ratio = comm.current_price / max(0.5, comm.base_price)
                    elastic_mult = 1.05 + min(1.2, max(0.0, (price_ratio - 1.0) * 0.65))
                    replenished = (comm.daily_consumption * elastic_mult) * day_fraction
                else:
                    replenished = (comm.daily_consumption * 0.82) * day_fraction

                if comm.origin_biome and comm.origin_biome in blocked_set:
                    replenished *= 0.15
                    disruptions.append(f"{comm.id} (ruta desde '{comm.origin_biome}' cortada)")
                else:
                    replenished *= tariff_factor

                if flour_subsidy and comm.id in staples:
                    replenished += (comm.daily_consumption * 0.45) * day_fraction

            comm.total_stock = round(max(0.0, comm.total_stock - consumed + replenished), 3)
            comm.update_price_from_scarcity()
            if flour_subsidy and comm.id in staples:
                comm.current_price = round(max(comm.min_price, comm.current_price * 0.80), 2)

        self.last_supply_disruptions = disruptions

    def execute_transaction(self, buyer_name: str, comm_id: str, quantity: float,
                            buyer_funds: float, price_multiplier: float = 1.0) -> Dict[str, Any]:
        """Ejecuta una compra en el mercado abierto con impacto inmediato de precios y multiplicador de confianza."""
        comm = self.get_commodity(comm_id)
        if not comm:
            return {"success": False, "reason": f"El recurso '{comm_id}' no existe en el mercado."}

        if comm.total_stock < quantity:
            return {
                "success": False,
                "reason": f"Stock insuficiente en mercado. Solo quedan {comm.total_stock:.1f} unidades de {comm.name}."
            }

        unit_effective = round(max(comm.min_price, comm.current_price * max(0.25, float(price_multiplier))), 2)
        total_cost = round(unit_effective * quantity, 2)
        if buyer_funds < total_cost:
            return {
                "success": False,
                "reason": f"Fondos insuficientes. Se requieren {total_cost:.2f} {self.currency_name} pero {buyer_name} tiene {buyer_funds:.2f}."
            }

        comm.total_stock = round(comm.total_stock - quantity, 2)
        base_unit_snapshot = comm.current_price
        comm.update_price_from_scarcity()

        return {
            "success": True,
            "commodity_id": comm.id,
            "commodity_name": comm.name,
            "quantity": quantity,
            "base_unit_price": base_unit_snapshot,
            "unit_price": unit_effective,
            "price_multiplier": price_multiplier,
            "total_cost": total_cost,
            "remaining_stock": comm.total_stock,
            "producer_npc": comm.producer_npc,
        }

    def dump_market_report(self) -> str:
        header = (
            "MERCADO GREMIAL DE RECURSOS ESCASOS DE AETHELGARD"
            if self.era_name == "Aethelgard"
            else f"MERCADO REGIONAL DE RECURSOS — {self.era_name.upper()} ({self.currency_symbol})"
        )
        lines = [
            "=================================================================",
            header,
            "================================================================="
        ]
        for c in self.commodities.values():
            status = "CRÍTICO" if c.total_stock < c.daily_consumption else ("TENSOR" if c.total_stock < c.daily_consumption * 2.5 else "ABUNDANTE")
            lines.append(f"  • {c.name.upper()} ({c.id}):")
            lines.append(f"      Precio: {c.current_price:.2f} {self.currency_symbol} (Base: {c.base_price:.2f} {self.currency_symbol}) | Stock: {c.total_stock:.1f} uds | Estado: [{status}]")
        lines.append("=================================================================")
        return "\n".join(lines)
