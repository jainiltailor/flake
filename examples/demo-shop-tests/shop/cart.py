"""The shopping cart and promo codes."""

from shop.catalogue import find

PROMO_CODES = {"WINTER10": 10, "STAFF25": 25}

# The promo code applied to this session, shared by the checkout pages.
active_promo = {"code": None}


def apply_code(code):
    code = code.strip().upper()
    if code not in PROMO_CODES:
        raise ValueError(f"Unknown promo code: {code}")
    active_promo["code"] = code
    return PROMO_CODES[code]


def clear_code():
    active_promo["code"] = None


def total_pence(skus):
    subtotal = sum(find(sku).price_pence for sku in skus)
    code = active_promo["code"]
    if code:
        subtotal -= subtotal * PROMO_CODES[code] // 100
    return subtotal
