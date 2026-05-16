import allure
import data
import urls


class TestTransitionPage:

    @allure.title('Проверка перехода по логотипу Яндекса')
    def test_yandex_logo_transition(self, transition_page):
        transition_page.click_yandex_logo()
        assert urls.YANDEX_URL in transition_page.get_current_url()
        assert transition_page.check_search_string()

    @allure.title('Проверка перехода по логотипу Самоката')
    def test_samokat_logo_transition(self, transition_page):
        transition_page.click_samokat_logo()
        assert urls.MAIN_PAGE_URL in transition_page.get_current_url()
        assert data.MAIN_PAGE_TEXT in transition_page.check_main_page()
