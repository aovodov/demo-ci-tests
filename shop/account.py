"""Личный кабинет: экспорт заказов в CSV, электронный чек и бонусы."""

from dataclasses import dataclass

LOYALTY_SPEND_ENABLED = False


@dataclass(frozen=True)
class Order:
    order_id: str
    date: str
    customer: str
    status: str
    total_rub: float


ORDERS = [
    Order("ORD-1041", "2026-11-28", "anna@shop.example", "DELIVERED", 1250.50),
    Order("ORD-1042", "2026-11-30", "anna@shop.example", "PAID", 890.00),
    Order("ORD-1043", "2026-12-01", "anna@shop.example", "PROCESSING", 2140.50),
]


def export_orders_csv(orders: list[Order]) -> str:
    header = "order_id,date,customer,status,total_rub"
    rows = [
        f"{o.order_id},{o.date},{o.customer},{o.status},{o.total_rub:.2f}"
        for o in orders
    ]
    return "\n".join([header, *rows]) + "\n"


def render_receipt_html(order_id: str) -> str:
    return (
        '<!doctype html><html lang="ru"><head><meta charset="utf-8">'
        f"<title>Чек №{order_id}</title></head>"
        '<body style="font-family: sans-serif; padding: 16px;">'
        f"<h3>Электронный чек №{order_id}</h3>"
        "<p>Продавец: ООО «Интернет-магазин» · ИНН 7701234567</p>"
        '<table border="1" cellspacing="0" cellpadding="6">'
        "<tr><th>Товар</th><th>Кол-во</th><th>Сумма</th></tr>"
        "<tr><td>Кормушка деревянная</td><td>1</td><td>1 250.50 ₽</td></tr>"
        "<tr><td>Скворечник сосновый</td><td>1</td><td>890.00 ₽</td></tr>"
        "</table>"
        "<p><strong>Итого оплачено: 2 140.50 ₽</strong></p>"
        "</body></html>\n"
    )


def spend_bonus_points(balance: int, order_total: float, points_to_spend: int) -> tuple[int, float]:
    if points_to_spend > balance:
        raise ValueError("Недостаточно бонусных баллов")
    return balance - points_to_spend, round(order_total - points_to_spend, 2)
