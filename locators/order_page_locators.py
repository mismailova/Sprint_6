from selenium.webdriver.common.by import By


class OrderPageLocators:

    NAME_LOCATOR = By.XPATH, '//*[@placeholder="* Имя"]'
    SURNAME_LOCATOR = By.XPATH, '//*[@placeholder="* Фамилия"]'
    ADDRESS_LOCATOR = By.XPATH, '//*[@placeholder="* Адрес: куда привезти заказ"]'
    METRO_STATION_LOCATOR = By.XPATH, '//*[@placeholder="* Станция метро"]'
    PHONE_NUMBER_LOCATOR = By.XPATH, '//*[@placeholder="* Телефон: на него позвонит курьер"]'
    NEXT_BUTTON = By.XPATH, '//*[text()="Далее"]'
    DATE_LOCATOR = By.XPATH, '//*[@placeholder="* Когда привезти самокат"]'
    NEXT_DAY_LOCATOR = By.XPATH, '//*[contains(@class, "react-datepicker__day--today")]//following::*[contains(@class, "react-datepicker__day")]'
    RENT_PERIOD_LOCATOR = By.XPATH, '//*[text()="* Срок аренды"]'
    COMMENT_LOCATOR = By.XPATH, '//*[@placeholder="Комментарий для курьера"]'
    ORDER_BUTTON = By.XPATH, '//*[contains(@class, "Order_Buttons")]//*[text()="Заказать"]'
    CONFIRM_BUTTON = By.XPATH, '//*[text()="Да"]'
    ORDER_INFO = By.XPATH, '//*[contains(text(), "Заказ оформлен")]'

    # Динамический локатор для выбора названия станции метро из списка
    @staticmethod
    def station_name_locator(station_name):
        return By.XPATH, f'//*[contains(@class, "Order_Text") and text()="{station_name}"]'

    # Динамический локатор для выбора периода аренды
    @staticmethod
    def period_locator(period):
        return By.XPATH, f'//*[contains(@class, "Dropdown-option") and text()="{period}"]'

    # Динамический локатор для выбора цвета самоката
    @staticmethod
    def color_locator(color):
        return By.XPATH, f'//*[contains(@class, "Checkbox_Label") and text()="{color}"]'
