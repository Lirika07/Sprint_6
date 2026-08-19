import allure
from pages.home_page import HomePage
from utils.urls import Urls

@allure.epic("UI Тестирование сервиса Яндекс.Самокат")
@allure.feature("Навигация через логотипы")
class TestLogosNavigation:

    @allure.title("Клик по логотипу 'Самокат' со страницы заказа возвращает на главную")
    def test_click_scooter_logo_navigates_to_home_page(self, driver):
        home_page = HomePage(driver)
        home_page.dismiss_cookie_banner()
        
        # Переходим на страницу заказа
        home_page.click_header_order_button()
        assert Urls.ORDER_URL in driver.current_url, "Не произошел переход на страницу заказа"

        # Кликаем на логотип Самоката и проверяем возврат
        home_page.click_scooter_logo()
        assert driver.current_url == Urls.BASE_URL, "Логотип 'Самокат' не вернул пользователя на главную страницу"

    @allure.title("Клик по логотипу 'Яндекс' открывает главную страницу Дзена в новой вкладке")
    def test_click_yandex_logo_opens_dzen_in_new_tab(self, driver):
        home_page = HomePage(driver)
        home_page.dismiss_cookie_banner()

        home_page.click_yandex_logo()
        home_page.switch_to_opened_tab()
        home_page.wait_for_url_match("dzen.ru")

        assert "dzen.ru" in driver.current_url, "Редирект на главную страницу Дзена не произошел"