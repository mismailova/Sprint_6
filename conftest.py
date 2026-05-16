import pytest
from selenium import webdriver
from pages.main_page import MainPage
from pages.order_page import OrderPage
from pages.transition_page import TransitionPage


@pytest.fixture
def driver():
    driver = webdriver.Firefox()
    yield driver
    driver.quit()

@pytest.fixture
def main_page(driver):
    page = MainPage(driver)
    return page

@pytest.fixture
def order_page(driver):
    page = OrderPage(driver)
    return page

@pytest.fixture
def transition_page(driver):
    page = TransitionPage(driver)
    return page
