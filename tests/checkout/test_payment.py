import allure
import pytest

from shop.checkout import authorize_payment


@allure.epic("Покупка")
@allure.feature("Оформление и оплата")
@allure.story("Оплата картой")
@allure.suite("Оплата E2E")
@allure.label("owner", "maria.sdet")
@allure.label("layer", "e2e")
@allure.severity(allure.severity_level.BLOCKER)
@allure.tag("smoke", "payments", "e2e")
class TestCardPayment:

    @pytest.mark.parametrize("card_type", ["VISA", "MIR"])
    @allure.description("Параметризованная проверка авторизации платежа для поддерживаемых платёжных систем.")
    def test_pay_order_by_card(self, card_type):
        allure.dynamic.title(f"Оплата заказа банковской картой [{card_type}]")
        allure.dynamic.parameter("cardType", card_type)
        allure.dynamic.parameter("amount", "2140.50 ₽")

        with allure.step("Создать заказ на сумму 2140.50 ₽"):
            order_id = "ORD-1043"

        with allure.step(f"Авторизовать платёж картой {card_type}"):
            try:
                payment = authorize_payment(order_id, card_type=card_type, amount=2140.50)
            except TimeoutError as exc:
                allure.attach(
                    f"POST /api/v1/payments/authorize HTTP/1.1\nX-Payment-System: {card_type}\n\n"
                    f"HTTP/1.1 504 Gateway Timeout\n{exc}\n",
                    name="Таймаут шлюза МИР",
                    attachment_type=allure.attachment_type.TEXT,
                )
                raise
            allure.attach(
                payment.trace,
                name="HTTP-трассировка платежа",
                attachment_type=allure.attachment_type.TEXT,
            )

        with allure.step("Проверить переход заказа в статус PAID"):
            assert payment.status == "PAID"
