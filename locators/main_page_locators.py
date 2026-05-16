from selenium.webdriver.common.by import By


class MainPageLocators:

    QUESTION_LOCATOR = By.ID, 'accordion__heading-{}'
    ANSWER_LOCATOR = By.ID, 'accordion__panel-{}'
    QUESTION_LOCATOR_TO_SCROLL = By.ID, 'accordion__heading-7'
    ORDER_BUTTON_MIDDLE = By.XPATH, '//div[contains(@class, "Home_FinishButton")]//button[text()="Заказать"]'
    CLOSE_COOKIE_BUTTON = By.XPATH, '//*[text()="да все привыкли"]'
    MAIN_PAGE = By.XPATH, '//*[contains(@class, "Home_FirstPart")]'
