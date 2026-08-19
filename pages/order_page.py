import allure
from selenium.webdriver.common.keys import Keys
from pages.base_page import BasePage
from utils.locators import OrderPageLocators

class OrderPage(BasePage):

    @allure.step("Заполнить данные клиента на первом шаге")
    def fill_first_step_form(self, client_data: dict):
        self.fill_input(OrderPageLocators.INPUT_NAME, client_data["first_name"])
        self.fill_input(OrderPageLocators.INPUT_SURNAME, client_data["last_name"])
        self.fill_input(OrderPageLocators.INPUT_ADDRESS, client_data["delivery_address"])
        
        self.fill_input(OrderPageLocators.INPUT_SUBWAY, client_data["subway_station"])
        self.click_to_element(OrderPageLocators.DROPDOWN_SUBWAY_ITEM)
        
        self.fill_input(OrderPageLocators.INPUT_PHONE, client_data["phone_number"])
        self.click_to_element(OrderPageLocators.BUTTON_GO_NEXT)

    @allure.step("Заполнить параметры аренды на втором шаге")
    def fill_second_step_form(self, client_data: dict):
        date_input = self.wait_for_element_visible(OrderPageLocators.INPUT_DELIVERY_DATE)
        date_input.send_keys(client_data["order_date"])
        date_input.send_keys(Keys.ENTER)

        self.click_to_element(OrderPageLocators.DROPDOWN_RENTAL_DURATION)
        self.click_to_element(OrderPageLocators.rental_option_by_name(client_data["duration"]))

        if client_data["scooter_color"] == "black":
            self.click_to_element(OrderPageLocators.CHECKBOX_BLACK)
        elif client_data["scooter_color"] == "grey":
            self.click_to_element(OrderPageLocators.CHECKBOX_GREY)

        if client_data.get("courier_comment"):
            self.fill_input(OrderPageLocators.INPUT_COMMENT, client_data["courier_comment"])

        self.click_to_element(OrderPageLocators.BUTTON_SUBMIT_ORDER)

    @allure.step("Подтвердить создание заказа в модальном окне")
    def confirm_order_creation(self):
        self.click_to_element(OrderPageLocators.MODAL_CONFIRM_YES_BTN)

    @allure.step("Проверить наличие модального окна с подтверждением создания")
    def is_order_created_successfully(self) -> bool:
        return self.wait_for_element_visible(OrderPageLocators.SUCCESS_ORDER_HEADER).is_displayed()