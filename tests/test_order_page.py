import pytest
import allure
from pages.home_page import HomePage
from pages.order_page import OrderPage
from utils.test_data import ScooterTestData

@allure.epic("UI Тестирование сервиса Яндекс.Самокат")
@allure.feature("Оформление заказа")
class TestScooterOrderFlow:

    @allure.title("Позитивный флоу заказа через кнопку '{entry_button}'")
    @pytest.mark.parametrize("entry_button, test_client_data", [
        ("header", ScooterTestData.CUSTOMER_ONE),
        ("finish", ScooterTestData.CUSTOMER_TWO)
    ])
    def test_create_order_full_flow(self, driver, entry_button, test_client_data):
        home_page = HomePage(driver)
        order_page = OrderPage(driver)

        home_page.dismiss_cookie_banner()

        if entry_button == "header":
            home_page.click_header_order_button()
        else:
            home_page.click_bottom_order_button()

        order_page.fill_first_step_form(test_client_data)
        order_page.fill_second_step_form(test_client_data)
        order_page.confirm_order_creation()

        assert order_page.is_order_created_successfully(), "Всплывающее окно об успешном создании заказа не отобразилось"