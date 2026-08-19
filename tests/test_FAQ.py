import pytest
import allure
from pages.home_page import HomePage
from utils.test_data import ScooterTestData

@allure.epic("UI Тестирование сервиса Яндекс.Самокат")
@allure.feature("Блок FAQ 'Вопросы о важном'")
class TestScooterFAQ:

    @allure.title("Проверка соответствия ответа при клике на вопрос #{index}")
    @pytest.mark.parametrize("index, expected_answer_text", enumerate(ScooterTestData.ACCORDION_ANSWERS))
    def test_expand_and_check_faq_answer(self, driver, index, expected_answer_text):
        home_page = HomePage(driver)
        home_page.dismiss_cookie_banner()
        home_page.expand_faq_item(index)

        actual_text = home_page.get_faq_panel_text(index)
        assert actual_text == expected_answer_text, f"Текст ответа под индексом {index} некорректен"