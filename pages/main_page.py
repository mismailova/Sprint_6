import allure
from locators.main_page_locators import MainPageLocators
from pages.base_page import BasePage


class MainPage(BasePage):

    @allure.step('Кликнуть на вопрос')
    def click_question(self, number):
        locator_q_formatted = self.format_locators(MainPageLocators.QUESTION_LOCATOR, number)
        self.scroll_to_element(MainPageLocators.QUESTION_LOCATOR_TO_SCROLL)
        self.click_element(locator_q_formatted)

    @allure.step('Получить ответ на вопрос')
    def get_answer_text(self, number):
        locator_a_formatted = self.format_locators(MainPageLocators.ANSWER_LOCATOR, number)
        return self.get_text_from_element(locator_a_formatted)

    @allure.step('Проверить ответ')
    def check_answer(self, number, expected_text):
        self.click_question(number)
        actual_text = self.get_answer_text(number)
        return actual_text == expected_text
