import allure
from pages.home_page import HomePage
from utils.urls import Urls


@allure.epic("UI Тестирование сервиса Яндекс.Самокат")
@allure.feature("Навигация через логотипы")
class TestLogosNavigation:

    @allure.title("Клик по логотипу «Самокат» возвращает на главную")
    def test_click_scooter_logo_navigates_to_home_page(self, driver):
        home_page = HomePage(driver)
        home_page.open_url(Urls.BASE_URL)
        home_page.dismiss_cookie_banner()
        home_page.click_header_order_button()
        home_page.click_scooter_logo()
        home_page.wait_for_url_match(Urls.BASE_URL.rstrip("/"))
        assert home_page.get_current_url().rstrip("/") == Urls.BASE_URL.rstrip("/"), \
            "Логотип «Самокат» не вернул на главную страницу"

    @allure.title("Клик по логотипу «Яндекс» открывает Дзен в новой вкладке")
    def test_click_yandex_logo_opens_dzen_in_new_tab(self, driver):
        home_page = HomePage(driver)
        home_page.open_url(Urls.BASE_URL)
        home_page.dismiss_cookie_banner()
        home_page.click_yandex_logo()
        home_page.switch_to_opened_tab()
        home_page.wait_for_url_match("dzen.ru")
        assert "dzen.ru" in home_page.get_current_url(), \
            "Редирект на Дзен не произошёл"