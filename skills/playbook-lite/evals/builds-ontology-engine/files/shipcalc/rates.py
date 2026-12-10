"""Shipping cost rules."""

from .zones import zone_rate

FREE_SHIPPING_THRESHOLD = 50.00
PER_KG = 1.20
HEAVY_SURCHARGE_KG = 20.0
HEAVY_SURCHARGE = 7.50


def shipping_cost(subtotal: float, zone: str, weight_kg: float) -> float:
    """Return the shipping cost for an order."""
    if subtotal < 0 or weight_kg < 0:
        raise ValueError("subtotal and weight must be non-negative")
    if subtotal > FREE_SHIPPING_THRESHOLD:
        return 0.0
    cost = zone_rate(zone) + weight_kg * PER_KG
    if weight_kg > HEAVY_SURCHARGE_KG:
        cost += HEAVY_SURCHARGE
    return round(cost, 2)
