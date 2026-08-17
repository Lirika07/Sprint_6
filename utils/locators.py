from selenium.webdriver.common.by import By

class MainPageLocators:
    ACCEPT_COOKIE_BTN = (By.ID, "rcc-confirm-button")
    
    ORDER_BUTTON_HEADER = (By.XPATH, "//div[contains(@class, 'Header_Nav')]//button[text()='Заказать']")
    ORDER_BUTTON_MAIN = (By.XPATH, "//div[contains(@class, 'Home_FinishButton')]//button[text()='Заказать']")
    
    LOGO_SCOOTER = (By.XPATH, "//a[contains(@class, 'Header_LogoScooter')]")
    LOGO_YANDEX = (By.XPATH, "//a[contains(@class, 'Header_LogoYandex')]")

    @staticmethod
    def accordion_heading_by_index(index: int):
        return (By.ID, f"accordion__heading-{index}")

    @staticmethod
    def accordion_panel_by_index(index: int):
        return (By.XPATH, f"//div[@id='accordion__panel-{index}']/p")


class OrderPageLocators:
    # Шаг 1
    INPUT_NAME = (By.XPATH, "//input[@placeholder='* Имя']")
    INPUT_SURNAME = (By.XPATH, "//input[@placeholder='* Фамилия']")
    INPUT_ADDRESS = (By.XPATH, "//input[@placeholder='* Адрес: куда привезти заказ']")
    INPUT_SUBWAY = (By.XPATH, "//input[@placeholder='* Станция метро']")
    DROPDOWN_SUBWAY_ITEM = (By.XPATH, "//li[@class='select-search__row']")
    INPUT_PHONE = (By.XPATH, "//input[@placeholder='* Телефон: на него позвонит курьер']")
    BUTTON_GO_NEXT = (By.XPATH, "//button[text()='Далее']")

    # Шаг 2
    INPUT_DELIVERY_DATE = (By.XPATH, "//input[@placeholder='* Когда привезти самокат']")
    DROPDOWN_RENTAL_DURATION = (By.CLASS_NAME, "Dropdown-placeholder")
    
    @staticmethod
    def rental_option_by_name(duration_text: str):
        return (By.XPATH, f"//div[@class='Dropdown-option' and text()='{duration_text}']")

    CHECKBOX_BLACK = (By.ID, "black")
    CHECKBOX_GREY = (By.ID, "grey")
    INPUT_COMMENT = (By.XPATH, "//input[@placeholder='Комментарий для курьера']")
    BUTTON_SUBMIT_ORDER = (By.XPATH, "//div[contains(@class, 'Order_Buttons')]//button[text()='Заказать']")

    # Подтверждение
    MODAL_CONFIRM_YES_BTN = (By.XPATH, "//div[contains(@class, 'Order_Modal')]//button[text()='Да']")
    SUCCESS_ORDER_HEADER = (By.XPATH, "//div[contains(@class, 'Order_ModalHeader') and contains(text(), 'Заказ оформлен')]")