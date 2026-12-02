import json

import allure

from shop.cart import Cart
from shop.catalog import Product


@allure.epic("Покупка")
@allure.feature("Корзина")
@allure.story("Промокоды и скидки")
@allure.suite("Корзина API")
@allure.label("owner", "ivan.dev")
@allure.label("layer", "api")
@allure.severity(allure.severity_level.CRITICAL)
@allure.tag("regress", "api", "payments")
class TestPromoCode:

    @allure.title("Применение промокода WELCOME15 снижает сумму заказа на 15%")
    @allure.description(
        "После применения активного промокода `WELCOME15` к корзине на `2000.00 ₽` "
        "итог должен стать `1700.00 ₽`."
    )
    def test_apply_promo_code_reduces_total(self):
        promo_code = "WELCOME15"
        expected_total = 1700.00
        allure.dynamic.parameter("promoCode", promo_code)
        allure.dynamic.parameter("subtotal", "2000.00")

        with allure.step("Создать корзину на сумму 2000.00 ₽"):
            cart = Cart()
            cart.add(Product("SET-GARDEN-01", "Набор для сада", 2000.00))

        with allure.step("Применить промокод WELCOME15"):
            response = cart.apply_promo(promo_code)
            allure.attach(
                json.dumps(response, ensure_ascii=False, indent=2),
                name="Ответ Promo API",
                attachment_type=allure.attachment_type.JSON,
            )

        with allure.step("Проверить итоговую сумму после скидки (ожидается 1700.00 ₽)"):
            assert response["applied"] is True
            assert cart.total == expected_total, (
                f"Промокод {promo_code} принят, но итоговая сумма не уменьшилась: "
                f"ожидалось {expected_total:.2f} ₽, получено {cart.total:.2f} ₽"
            )
