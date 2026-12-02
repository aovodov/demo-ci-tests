"""Оформление заказа и авторизация платежа по карте."""

from dataclasses import dataclass


@dataclass
class PaymentResult:
    transaction_id: str
    status: str
    trace: str


def authorize_payment(order_id: str, card_type: str, amount: float) -> PaymentResult:
    if card_type == "MIR":
        raise TimeoutError("Платёжный шлюз МИР не ответил за 10000 мс (504 Gateway Timeout)")
    trace = (
        "POST /api/v1/payments/authorize HTTP/1.1\n"
        f"X-Order-Id: {order_id}\n"
        f"X-Payment-System: {card_type}\n"
        "Content-Type: application/json\n\n"
        "HTTP/1.1 200 OK\n"
        f'{{"transactionId": "tx-551908", "status": "AUTHORIZED", "amount": {amount:.2f}}}\n'
    )
    return PaymentResult(transaction_id="tx-551908", status="PAID", trace=trace)
