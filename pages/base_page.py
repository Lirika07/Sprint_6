import allure
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC


class BasePage:
    def __init__(self, driver):
        self.driver = driver
        self.wait = WebDriverWait(driver, 10)

    @allure.step("Открыть URL: {url}")
    def open_url(self, url: str):
        self.driver.get(url)

    @allure.step("Ожидание видимого элемента: {locator}")
    def wait_for_element_visible(self, locator):
        return self.wait.until(EC.visibility_of_element_located(locator))

    @allure.step("Клик по элементу: {locator}")
    def click_to_element(self, locator):
        element = self.wait.until(EC.element_to_be_clickable(locator))
        element.click()

    @allure.step("Ввод текста '{text}' в поле: {locator}")
    def fill_input(self, locator, text: str):
        element = self.wait_for_element_visible(locator)
        element.clear()
        element.send_keys(text)

    @allure.step("Получение текста элемента: {locator}")
    def get_element_text(self, locator) -> str:
        element = self.wait_for_element_visible(locator)
        return element.text

    @allure.step("Скролл до элемента: {locator}")
    def scroll_into_view(self, locator):
        element = self.driver.find_element(*locator)
        self.driver.execute_script("arguments[0].scrollIntoView();", element)

    @allure.step("Переход на новую вкладку")
    def switch_to_opened_tab(self):
        self.wait.until(lambda d: len(d.window_handles) > 1)
        self.driver.switch_to.window(self.driver.window_handles[1])

    @allure.step("Ожидание URL, содержащего: {url_part}")
    def wait_for_url_match(self, url_part: str):
        return self.wait.until(EC.url_contains(url_part))

    @allure.step("Получить текущий URL")
    def get_current_url(self) -> str:
        return self.driver.current_url