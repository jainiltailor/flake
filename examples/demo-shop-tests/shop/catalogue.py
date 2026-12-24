"""Products and their tags."""

from dataclasses import dataclass, field


@dataclass
class Product:
    sku: str
    name: str
    price_pence: int
    tags: list = field(default_factory=list)


PRODUCTS = {
    "MUG-01": Product("MUG-01", "Winter mug", 1200, ["gift", "kitchen"]),
    "SCF-02": Product("SCF-02", "Wool scarf", 2500, ["gift", "sale"]),
    "CND-03": Product("CND-03", "Pine candle", 900, ["sale", "home"]),
}


def find(sku):
    return PRODUCTS[sku]


def tags_for(skus):
    """Every tag used by the given products, without repeats."""
    return sorted({tag for sku in skus for tag in find(sku).tags})
