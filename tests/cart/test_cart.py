import json

import allure

from shop.cart import Cart
from shop.catalog import PRODUCTS


@allure.epic("Покупка")
@allure.feature("Корзина")
@allure.story("Добавление товаров")
@allure.suite("Корзина UI")
@allure.label("owner", "maria.sdet")
@allure.label("layer", "ui")
@allure.severity(allure.severity_level.CRITICAL)
@allure.tag("smoke", "ui")
class TestCart:

    @allure.title("Добавление товара в корзину и обновление счётчика")
    @allure.description("Проверяет добавление двух товаров в корзину и расчёт итоговой суммы.")
    def test_add_item_updates_counter(self):
        cart = Cart()

        with allure.step("Добавить «Кормушка деревянная» и «Скворечник сосновый» в корзину"):
            cart.add(PRODUCTS[0])
            cart.add(PRODUCTS[1])

        with allure.step("Проверить состояние корзины и счётчик в шапке"):
            allure.attach(
                json.dumps(cart.to_dict(), ensure_ascii=False, indent=2),
                name="Состояние корзины",
                attachment_type=allure.attachment_type.JSON,
            )
            assert cart.items_count == 2
            assert cart.total == 2140.50
