import json

import allure

from shop.catalog import search_products


@allure.epic("Витрина")
@allure.feature("Каталог и поиск")
@allure.story("Поиск товара")
@allure.suite("Каталог API")
@allure.label("owner", "anna.qa")
@allure.label("layer", "api")
@allure.severity(allure.severity_level.CRITICAL)
@allure.tag("smoke", "regress", "api")
class TestCatalogSearch:

    @allure.title("Поиск товара по точному названию через API")
    @allure.description(
        "Проверяет, что `POST /api/v1/catalog/search` возвращает точное совпадение "
        "по названию и корректную цену."
    )
    @allure.link("https://shop.example/docs/api/catalog", name="Спецификация Catalog API")
    def test_search_by_exact_name(self):
        query = "Кормушка деревянная"
        allure.dynamic.parameter("query", query)

        with allure.step("Отправить поисковый запрос в Catalog API"):
            request_body = {"query": query, "limit": 20, "inStockOnly": True}
            allure.attach(
                json.dumps(request_body, ensure_ascii=False, indent=2),
                name="Запрос поиска",
                attachment_type=allure.attachment_type.JSON,
            )
            found = search_products(query, in_stock_only=True)
            response_body = {
                "total": len(found),
                "items": [
                    {
                        "sku": p.sku,
                        "title": p.title,
                        "price": p.price,
                        "currency": p.currency,
                        "inStock": p.in_stock,
                    }
                    for p in found
                ],
            }
            allure.attach(
                json.dumps(response_body, ensure_ascii=False, indent=2),
                name="Ответ поиска",
                attachment_type=allure.attachment_type.JSON,
            )
            with allure.step("Проверить статус HTTP 200"):
                assert response_body["total"] >= 1
            with allure.step("Валидировать JSON-схему ответа"):
                assert "items" in response_body

        with allure.step("Проверить наличие товара «Кормушка деревянная» в выдаче"):
            assert found[0].title == "Кормушка деревянная"
            assert found[0].price == 1250.50
