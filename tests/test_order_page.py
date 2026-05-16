import allure
import pytest
from locators.header_page_locators import HeaderPageLocators
from locators.main_page_locators import MainPageLocators
import data


class TestOrderPage:

    @pytest.mark.parametrize('locator, order_data',[(HeaderPageLocators.ORDER_BUTTON_HEADER, data.ORDER_DATA_1), (MainPageLocators.ORDER_BUTTON_MIDDLE, data.ORDER_DATA_2)])
    @allure.title('Успешное создание заказа')
    @allure.description('Проверяется позитивный кейс создания заказа с 2 наборами данных')
    def test_create_order_success(self, locator, order_data, order_page):
        order_page.click_order_button(locator)
        order_page.fill_first_form(order_data)
        order_page.fill_second_form(order_data)
        order_page.create_order()
        assert order_page.check_order()
