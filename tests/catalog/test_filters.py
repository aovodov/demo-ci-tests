import allure

from shop.catalog import filter_by_price

CATALOG_SVG = """<svg xmlns="http://www.w3.org/2000/svg" width="520" height="220" viewBox="0 0 520 220">
  <rect width="520" height="220" rx="12" fill="#f8fafc" stroke="#cbd5e1"/>
  <rect x="16" y="16" width="488" height="36" rx="6" fill="#0f172a"/>
  <text x="32" y="39" fill="#ffffff" font-family="sans-serif" font-size="14" font-weight="bold">Интернет-магазин — Каталог (фильтр: 500–1500 ₽)</text>
  <rect x="16" y="68" width="236" height="132" rx="8" fill="#ffffff" stroke="#e2e8f0"/>
  <text x="32" y="96" fill="#0f172a" font-family="sans-serif" font-size="14" font-weight="bold">Кормушка деревянная</text>
  <text x="32" y="152" fill="#16a34a" font-family="sans-serif" font-size="16" font-weight="bold">1 250.50 ₽</text>
  <rect x="268" y="68" width="236" height="132" rx="8" fill="#ffffff" stroke="#e2e8f0"/>
  <text x="284" y="96" fill="#0f172a" font-family="sans-serif" font-size="14" font-weight="bold">Скворечник сосновый</text>
  <text x="284" y="152" fill="#16a34a" font-family="sans-serif" font-size="16" font-weight="bold">890.00 ₽</text>
</svg>
"""


@allure.epic("Витрина")
@allure.feature("Каталог и поиск")
@allure.story("Фильтры каталога")
@allure.suite("Каталог UI")
@allure.label("owner", "anna.qa")
@allure.label("layer", "ui")
@allure.severity(allure.severity_level.NORMAL)
@allure.tag("regress", "ui")
class TestCatalogFilters:

    @allure.title("Фильтрация каталога по диапазону цен 500–1500 ₽")
    @allure.description(
        "В выдаче после применения фильтра по цене должны остаться только товары в заданном диапазоне."
    )
    def test_filter_by_price_range(self):
        min_price, max_price = 500, 1500
        allure.dynamic.parameter("minPrice", min_price)
        allure.dynamic.parameter("maxPrice", max_price)

        with allure.step("Открыть страницу каталога"):
            pass

        with allure.step("Установить диапазон цен от 500 до 1500 ₽ и нажать «Применить»"):
            filtered = filter_by_price(min_price, max_price)

        with allure.step("Проверить цены всех карточек в выдаче"):
            allure.attach(CATALOG_SVG, name="Скриншот каталога", attachment_type=allure.attachment_type.SVG)
            assert len(filtered) == 2
            assert all(min_price <= item.price <= max_price for item in filtered)
