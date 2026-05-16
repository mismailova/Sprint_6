from selenium.webdriver.common.by import By


class HeaderPageLocators:

    ORDER_BUTTON_HEADER = By.XPATH, '//div[contains(@class, "Header_Nav")]/following::button[text()="Заказать"]'
    YANDEX_LOGO = By.XPATH, '//*[contains(@class, "Header_LogoYandex")]'
    SAMOKAT_LOGO = By.XPATH, '//*[contains(@class, "Header_LogoScooter")]'
