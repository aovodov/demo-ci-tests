import allure

from shop.account import render_receipt_html


@allure.epic("Личный кабинет")
@allure.feature("История заказов")
@allure.story("Электронный чек")
@allure.suite("Личный кабинет UI")
@allure.label("owner", "maria.sdet")
@allure.label("layer", "ui")
@allure.severity(allure.severity_level.MINOR)
@allure.tag("regress", "ui")
class TestOrderReceipt:

    @allure.title("Электронный чек содержит список товаров и реквизиты продавца")
    @allure.description("Проверяет рендеринг HTML-чека после оплаты заказа.")
    def test_receipt_html_contains_items(self):
        with allure.step("Открыть электронный чек заказа №ORD-1043"):
            html = render_receipt_html("ORD-1043")

        with allure.step("Проверить перечень товаров, ИНН и итоговую сумму"):
            allure.attach(
                html,
                name="Электронный чек (HTML)",
                attachment_type=allure.attachment_type.HTML,
            )
            assert "Кормушка деревянная" in html
            assert "ИНН 7701234567" in html
            assert "2 140.50 ₽" in html
