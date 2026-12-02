import allure
import pytest

from shop.account import LOYALTY_SPEND_ENABLED, spend_bonus_points


@allure.epic("Личный кабинет")
@allure.feature("Программа лояльности")
@allure.story("Списание баллов")
@allure.suite("Личный кабинет API")
@allure.label("owner", "ivan.dev")
@allure.label("layer", "api")
@allure.severity(allure.severity_level.NORMAL)
@allure.tag("regress", "api")
class TestLoyaltyPoints:

    @allure.title("Списание бонусных баллов при оформлении заказа")
    @allure.description("Проверяет частичную оплату заказа накопленными бонусными баллами.")
    def test_spend_bonus_points(self):
        if not LOYALTY_SPEND_ENABLED:
            pytest.skip("Пропущен: фича-флаг loyalty.points.spend отключён на тестовом стенде ветки feature")

        with allure.step("Проверить баланс бонусов покупателя (500 баллов)"):
            balance = 500

        with allure.step("Оформить заказ со списанием 300 бонусных баллов"):
            new_balance, payable = spend_bonus_points(balance, order_total=2140.50, points_to_spend=300)
            assert new_balance == 200
            assert payable == 1840.50
