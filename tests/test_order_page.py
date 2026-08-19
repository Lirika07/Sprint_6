import allure
from pages.home_page import HomePage
from pages.order_page import OrderPage
from utils.data import ScooterTestData
from utils.urls import Urls


@allure.epic("UI Тестирование сервиса Яндекс.Самокат")
@allure.feature("Оформление заказа")
class TestScooterOrderFlow:

    @allure.title("Позитивный флоу заказа через верхнюю кнопку «Заказать»")
    def test_create_order_from_header_button(self, driver):
        home_page = HomePage(driver)
        order_page = OrderPage(driver)

        home_page.open_url(Urls.BASE_URL)
        home_page.dismiss_cookie_banner()
        home_page.click_header_order_button()

        order_page.fill_first_step_form(ScooterTestData.CUSTOMER_ONE)
        order_page.fill_second_step_form(ScooterTestData.CUSTOMER_ONE)
        order_page.confirm_order_creation()

        assert order_page.is_order_created_successfully(), \
            "Окно об успешном создании заказа не отобразилось"

    @allure.title("Позитивный флоу заказа через нижнюю кнопку «Заказать»")
    def test_create_order_from_bottom_button(self, driver):
        home_page = HomePage(driver)
        order_page = OrderPage(driver)

        home_page.open_url(Urls.BASE_URL)
        home_page.dismiss_cookie_banner()
        home_page.click_bottom_order_button()

        order_page.fill_first_step_form(ScooterTestData.CUSTOMER_TWO)
        order_page.fill_second_step_form(ScooterTestData.CUSTOMER_TWO)
        order_page.confirm_order_creation()

        assert order_page.is_order_created_successfully(), \
            "Окно об успешном создании заказа не отобразилось"