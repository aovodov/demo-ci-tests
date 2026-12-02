"""Каталог товаров: поиск, фильтрация по цене и форматирование сумм."""

from dataclasses import dataclass


@dataclass(frozen=True)
class Product:
    sku: str
    title: str
    price: float
    currency: str = "RUB"
    in_stock: bool = True


PRODUCTS = [
    Product("FEED-WOOD-01", "Кормушка деревянная", 1250.50),
    Product("HOUSE-PINE-04", "Скворечник сосновый", 890.00),
    Product("SEED-MIX-02", "Смесь семян для птиц 1 кг", 320.00),
    Product("BENCH-OAK-09", "Садовая скамья дубовая", 4990.00),
]


def search_products(query: str, *, in_stock_only: bool = True) -> list[Product]:
    needle = query.strip().lower()
    return [
        p
        for p in PRODUCTS
        if needle in p.title.lower() and (not in_stock_only or p.in_stock)
    ]


def filter_by_price(min_price: float, max_price: float) -> list[Product]:
    return [p for p in PRODUCTS if min_price <= p.price <= max_price]


def format_price(amount: float) -> str:
    return f"{amount:.2f} ₽"
