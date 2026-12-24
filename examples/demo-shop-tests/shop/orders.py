"""Placing orders."""

import random

from shop.cart import total_pence

orders = {}


def new_order_id():
    """A short order number that is easy to read out on the phone."""
    return f"A{random.randint(1000, 9999)}"


def place_order(skus):
    order_id = new_order_id()
    orders[order_id] = {"skus": list(skus), "total_pence": total_pence(skus)}
    return order_id
