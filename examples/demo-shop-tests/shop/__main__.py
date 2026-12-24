from shop.cart import total_pence
from shop.delivery import arrives_by_text

basket = ["MUG-01", "SCF-02"]
print(f"Basket total: £{total_pence(basket) / 100:.2f}")
print(arrives_by_text())
