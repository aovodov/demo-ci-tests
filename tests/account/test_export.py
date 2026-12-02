import allure

from shop.account import ORDERS, export_orders_csv


@allure.epic("Личный кабинет")
@allure.feature("История заказов")
@allure.story("Экспорт в CSV")
@allure.suite("Личный кабинет API")
@allure.label("owner", "anna.qa")
@allure.label("layer", "api")
@allure.severity(allure.severity_level.NORMAL)
@allure.tag("regress", "api")
class TestOrderExport:

    @allure.title("Экспорт истории заказов в CSV включает заголовок и все строки")
    @allure.description(
        "Проверяет выгрузку всех заказов пользователя в CSV-файл с корректными заголовками и разделителями."
    )
    def test_export_orders_to_csv(self):
        with allure.step("Запросить выгрузку заказов в формате CSV"):
            csv_text = export_orders_csv(ORDERS)

        with allure.step("Проверить заголовок и 3 строки заказов в файле"):
            allure.attach(
                csv_text,
                name="Выгрузка заказов (CSV)",
                attachment_type=allure.attachment_type.CSV,
            )
            lines = csv_text.strip().splitlines()
            assert lines[0] == "order_id,date,customer,status,total_rub"
            assert len(lines) == 4
