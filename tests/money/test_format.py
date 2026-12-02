import allure

from shop.catalog import format_price


@allure.epic("Витрина")
@allure.feature("Каталог и поиск")
@allure.story("Вывод цены")
@allure.suite("Утилиты (Unit)")
@allure.label("owner", "ivan.dev")
@allure.label("layer", "unit")
@allure.severity(allure.severity_level.CRITICAL)
@allure.tag("regress", "unit")
class TestPriceFormat:

    @allure.title("Цена всегда форматируется ровно с двумя знаками после запятой")
    @allure.description(
        "Дробная сумма вроде `1250.5` должна выводиться как `1250.50 ₽`, без обрезания конечного нуля."
    )
    def test_format_price_two_decimals(self):
        amount = 1250.5
        allure.dynamic.parameter("amount", str(amount))

        with allure.step("Отформатировать сумму 1250.5 в рубли"):
            formatted = format_price(amount)
            assert formatted == "1250.50 ₽", (
                f"Ожидалось «1250.50 ₽», получено «{formatted}»: "
                "у цены должно быть ровно два знака после запятой"
            )
