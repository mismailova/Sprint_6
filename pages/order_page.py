import allure
import urls
from locators.main_page_locators import MainPageLocators
from locators.order_page_locators import OrderPageLocators
from pages.base_page import BasePage

class OrderPage(BasePage):

    @allure.step('Нажать кнопку "Заказать" на главной странице')
    def click_order_button(self, locator):
        self.go_to_url(urls.MAIN_PAGE_URL)
        self.click_element(MainPageLocators.CLOSE_COOKIE_BUTTON)
        self.scroll_to_element(locator)
        self.click_element(locator)

    @allure.step('Заполнить первую форму заказа')
    def fill_first_form(self, data_1):
        self.fill_input(OrderPageLocators.NAME_LOCATOR, data_1['name'])
        self.fill_input(OrderPageLocators.SURNAME_LOCATOR, data_1['surname'])
        self.fill_input(OrderPageLocators.ADDRESS_LOCATOR, data_1['address'])
        self.fill_input(OrderPageLocators.METRO_STATION_LOCATOR, data_1['metro_station'])
        self.click_element(OrderPageLocators.station_name_locator(data_1["metro_station"]))
        self.fill_input(OrderPageLocators.PHONE_NUMBER_LOCATOR, data_1['phone_number'])
        self.click_element(OrderPageLocators.NEXT_BUTTON)

    @allure.step('Заполнить вторую форму заказа')
    def fill_second_form(self, data_2):
        self.click_element(OrderPageLocators.DATE_LOCATOR)
        self.click_element(OrderPageLocators.NEXT_DAY_LOCATOR)
        self.click_element(OrderPageLocators.RENT_PERIOD_LOCATOR)
        self.click_element(OrderPageLocators.period_locator(data_2["period"]))
        self.click_element(OrderPageLocators.color_locator(data_2["color"]))
        self.fill_input(OrderPageLocators.COMMENT_LOCATOR, data_2["comment"])

    @allure.step('Нажать кнопку "Заказать"')
    def create_order(self):
        self.click_element(OrderPageLocators.ORDER_BUTTON)
        self.click_element(OrderPageLocators.CONFIRM_BUTTON)

    @allure.step('Проверить создание заказа')
    def check_order(self):
        return self.find_element_with_wait(OrderPageLocators.ORDER_INFO).is_displayed()


