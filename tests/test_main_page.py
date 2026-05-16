import allure
import pytest
from data import ANSWERS_DATA
from urls import MAIN_PAGE_URL


class TestMainPage:

    @pytest.mark.parametrize('number', [0, 1, 2, 3, 4, 5, 6, 7])
    @allure.title('Проверка вопросов и ответов на главной')
    @allure.description('Проверяется соответствие вопросов и ответов на главной странице приложения')
    def test_questions_and_answers_success(self, number, main_page):
        main_page.go_to_url(MAIN_PAGE_URL)
        expected_answer = ANSWERS_DATA[number]
        assert main_page.check_answer(number, expected_answer)
