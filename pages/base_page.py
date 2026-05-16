from selenium.webdriver.support import expected_conditions
from selenium.webdriver.support.wait import WebDriverWait


class BasePage:

    def __init__(self, driver):
        self.driver = driver
        self.timeout = 5
        self.wait = WebDriverWait(self.driver, self.timeout)

    def go_to_url(self, url):
            self.driver.get(url)

    def find_element_with_wait(self, locator):
            self.wait.until(expected_conditions.visibility_of_element_located(locator))
            return self.driver.find_element(*locator)

    def click_element(self, element):
        self.wait.until(expected_conditions.element_to_be_clickable(element))
        self.driver.find_element(*element).click()

    def format_locators(self, locator_1, number):
        method, locator = locator_1
        locator = locator.format(number)
        return method, locator

    def scroll_to_element(self, locator):
        element = self.wait.until(expected_conditions.presence_of_element_located(locator))
        self.driver.execute_script("arguments[0].scrollIntoView({block: 'center'});", element)
        return element

    def get_text_from_element(self, locator):
        return self.find_element_with_wait(locator).text

    def fill_input(self, locator, text):
        self.find_element_with_wait(locator).send_keys(text)

    def switch_to_another_window(self):
        windows_list =self.driver.window_handles
        self.driver.switch_to.window(windows_list[-1])

    def wait_new_window_to_open(self):
        self.wait.until(expected_conditions.number_of_windows_to_be(2))

    def wait_url(self, url):
        self.wait.until(expected_conditions.url_contains(url))

    def get_current_url(self):
        return self.driver.current_url
