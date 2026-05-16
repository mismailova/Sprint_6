import allure
from locators.header_page_locators import HeaderPageLocators
from locators.main_page_locators import MainPageLocators
from locators.transition_locators import TransitionPageLocators
from pages.base_page import BasePage
import urls


class TransitionPage(BasePage):

    @allure.step('Нажать на логотип Яндекса')
    def click_yandex_logo(self):
        self.go_to_url(urls.MAIN_PAGE_URL)
        self.click_element(HeaderPageLocators.YANDEX_LOGO)
        self.wait_new_window_to_open()
        self.switch_to_another_window()
        self.wait_url(urls.YANDEX_URL)

    @allure.step('Проверить отображение поисковой строки на сайте Яндекса')
    def check_search_string(self):
        return self.find_element_with_wait(TransitionPageLocators.SEARCH_STRING).is_displayed()

    @allure.step('Нажать на логотип Самоката')
    def click_samokat_logo(self):
        self.go_to_url(urls.MAIN_PAGE_URL)
        self.click_element(HeaderPageLocators.SAMOKAT_LOGO)

    @allure.step('Проверить отображение главной страницы')
    def check_main_page(self):
        return self.find_element_with_wait(MainPageLocators.MAIN_PAGE).text

