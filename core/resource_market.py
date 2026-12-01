"""
Módulo de Mercado y Recursos Escasos de Aethelgard (Resource Market).
Simula oferta, demanda, escasez física de materias primas y fluctuación
dinámica de precios en Monedas de Plata (MP).
"""
from dataclasses import dataclass
from typing import Dict, List, Any, Optional


@dataclass
class MarketCommodity:
    """Bien económico comerciable con stock limitado y elasticidad de precio."""
    id: str
    name: str
    base_price: float
    current_price: float
    total_stock: float       # Cantidad física disponible en el mercado
    daily_consumption: float # Tasa de consumo basal de la población
    min_price: float = 1.0
    max_price: float = 500.0

    def update_price_from_scarcity(self):
        """Ajusta el precio dinámicamente según la escasez relativa."""
        scarcity_ratio = max(0.01, self.total_stock) / max(1.0, self.daily_consumption * 3.0)
        if scarcity_ratio < 1.0:
            multiplier = 1.0 + (1.0 - scarcity_ratio) * 2.5
        else:
            multiplier = max(0.5, 1.0 - (scarcity_ratio - 1.0) * 0.15)

        self.current_price = round(max(self.min_price, min(self.max_price, self.base_price * multiplier)), 2)


class CityResourceMarket:
    """Mercado central gremial de Aethelgard."""
    def __init__(self):
        self.commodities: Dict[str, MarketCommodity] = {
            "trigo": MarketCommodity(id="trigo", name="Sacos de Trigo de Tierras Altas", base_price=8.0, current_price=8.0, total_stock=50.0, daily_consumption=12.0),
            "harina": MarketCommodity(id="harina", name="Harina Blanca de Fuerza", base_price=15.0, current_price=15.0, total_stock=30.0, daily_consumption=10.0),
            "madera_roble": MarketCommodity(id="madera_roble", name="Leña Seca de Roble de Sombraverde", base_price=10.0, current_price=10.0, total_stock=40.0, daily_consumption=8.0),
            "herramientas_hierro": MarketCommodity(id="herramientas_hierro", name="Herramientas de Forja y Corte", base_price=45.0, current_price=45.0, total_stock=15.0, daily_consumption=2.0),
            "cebada_malta": MarketCommodity(id="cebada_malta", name="Cebada Malteada y Lúpulo del Valle", base_price=12.0, current_price=12.0, total_stock=25.0, daily_consumption=6.0)
        }
        self.price_history: List[Dict[str, Any]] = []

    def get_commodity(self, comm_id: str) -> Optional[MarketCommodity]:
        return self.commodities.get(comm_id.lower())

    def simulate_consumption_and_replenishment(self, elapsed_ticks: int = 1):
        """Simula el flujo diario: consumo vecinal y reposición de caravanas."""
        for comm in self.commodities.values():
            consumed = comm.daily_consumption * (elapsed_ticks / 10.0)
            replenished = (comm.daily_consumption * 0.8) * (elapsed_ticks / 10.0)
            comm.total_stock = max(0.0, comm.total_stock - consumed + replenished)
            comm.update_price_from_scarcity()

    def execute_transaction(self, buyer_name: str, comm_id: str, quantity: float,
                            buyer_funds: float) -> Dict[str, Any]:
        """Ejecuta una compra en el mercado abierto con impacto inmediato de precios."""
        comm = self.get_commodity(comm_id)
        if not comm:
            return {"success": False, "reason": f"El recurso '{comm_id}' no existe en el mercado."}

        if comm.total_stock < quantity:
            return {
                "success": False,
                "reason": f"Stock insuficiente en mercado. Solo quedan {comm.total_stock:.1f} unidades de {comm.name}."
            }

        total_cost = round(comm.current_price * quantity, 2)
        if buyer_funds < total_cost:
            return {
                "success": False,
                "reason": f"Fondos insuficientes. Se requieren {total_cost:.2f} Monedas de Plata pero {buyer_name} tiene {buyer_funds:.2f}."
            }

        comm.total_stock -= quantity
        comm.update_price_from_scarcity()

        return {
            "success": True,
            "commodity_id": comm.id,
            "commodity_name": comm.name,
            "quantity": quantity,
            "unit_price": comm.current_price,
            "total_cost": total_cost,
            "remaining_stock": comm.total_stock
        }

    def dump_market_report(self) -> str:
        lines = [
            "=================================================================",
            "MERCADO GREMIAL DE RECURSOS ESCASOS DE AETHELGARD",
            "================================================================="
        ]
        for c in self.commodities.values():
            status = "CRÍTICO" if c.total_stock < c.daily_consumption else ("TENSOR" if c.total_stock < c.daily_consumption * 2.5 else "ABUNDANTE")
            lines.append(f"  • {c.name.upper()} ({c.id}):")
            lines.append(f"      Precio: {c.current_price:.2f} MP (Base: {c.base_price:.2f} MP) | Stock: {c.total_stock:.1f} uds | Estado: [{status}]")
        lines.append("=================================================================")
        return "\n".join(lines)
