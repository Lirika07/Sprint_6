import allure
from pages.base_page import BasePage
from utils.locators import MainPageLocators

class HomePage(BasePage):

    @allure.step("Согласиться с использованием куки")
    def dismiss_cookie_banner(self):
        try:
            self.click_to_element(MainPageLocators.ACCEPT_COOKIE_BTN)
        except Exception:
            pass

    @allure.step("Раскрыть вопрос аккордеона #{index}")
    def expand_faq_item(self, index: int):
        locator = MainPageLocators.accordion_heading_by_index(index)
        self.scroll_into_view(locator)
        self.click_to_element(locator)

    @allure.step("Получить текст раскрытого ответа #{index}")
    def get_faq_panel_text(self, index: int) -> str:
        locator = MainPageLocators.accordion_panel_by_index(index)
        return self.get_element_text(locator)

    @allure.step("Кликнуть по верхней кнопке 'Заказать'")
    def click_header_order_button(self):
        self.click_to_element(MainPageLocators.ORDER_BUTTON_HEADER)

    @allure.step("Кликнуть по нижней кнопке 'Заказать'")
    def click_bottom_order_button(self):
        self.scroll_into_view(MainPageLocators.ORDER_BUTTON_MAIN)
        self.click_to_element(MainPageLocators.ORDER_BUTTON_MAIN)

    @allure.step("Кликнуть по логотипу 'Самокат'")
    def click_scooter_logo(self):
        self.click_to_element(MainPageLocators.LOGO_SCOOTER)

    @allure.step("Кликнуть по логотипу 'Яндекс'")
    def click_yandex_logo(self):
        self.click_to_element(MainPageLocators.LOGO_YANDEX)