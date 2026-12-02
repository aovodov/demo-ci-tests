"""Корзина покупателя и расчёт скидок по промокодам."""

from dataclasses import dataclass, field

from shop.catalog import Product

PROMO_CODES = {
    "WELCOME15": 15,
}


@dataclass
class CartItem:
    product: Product
    qty: int = 1


@dataclass
class Cart:
    cart_id: str = "cart-88412"
    items: list[CartItem] = field(default_factory=list)
    promo_code: str | None = None
    discount_percent: int = 0

    def add(self, product: Product, qty: int = 1) -> None:
        self.items.append(CartItem(product=product, qty=qty))

    @property
    def items_count(self) -> int:
        return sum(item.qty for item in self.items)

    @property
    def subtotal(self) -> float:
        return round(sum(item.product.price * item.qty for item in self.items), 2)

    @property
    def total(self) -> float:
        factor = (100 - self.discount_percent) / 100
        return round(self.subtotal * factor, 2)

    def apply_promo(self, code: str) -> dict:
        percent = PROMO_CODES.get(code.upper(), 0)
        applied = percent > 0
        if applied:
            self.promo_code = code.upper()
            self.discount_percent = percent
        return {
            "promoCode": code.upper(),
            "applied": applied,
            "discountPercent": percent,
            "subtotal": self.subtotal,
            "total": self.total,
        }

    def to_dict(self) -> dict:
        return {
            "cartId": self.cart_id,
            "itemsCount": self.items_count,
            "items": [
                {"sku": i.product.sku, "qty": i.qty, "price": i.product.price}
                for i in self.items
            ],
            "total": self.total,
        }
