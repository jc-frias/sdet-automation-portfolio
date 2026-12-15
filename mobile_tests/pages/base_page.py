# base_page.py
from appium.webdriver.webdriver import WebDriver
from selenium.common.exceptions import TimeoutException
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC


class BasePage:
    def __init__(self, driver: WebDriver):
        self.driver = driver
        self.wait = WebDriverWait(self.driver, 10)


    def click_element(self, locator: tuple):
        try:
            element = self.wait.until(EC.element_to_be_clickable(locator))
            element.click()
        except TimeoutException:
            raise Exception(f" Framework Error: 10 seconds passed and it could not be clicked. {locator}") from None


    def get_text(self, locator: tuple) -> str:
        element = self.wait.until(EC.visibility_of_element_located(locator))
        return element.text


    def element_exists(self, locator: tuple) -> bool:
        return len(self.driver.find_elements(*locator)) > 0


    def is_displayed(self, locator: tuple) -> bool:
        try:
            self.wait.until(EC.visibility_of_element_located(locator))
            return True
        except TimeoutException:
            return False

    def is_gone(self, locator: tuple) -> bool:
        try:
            self.wait.until(EC.invisibility_of_element_located(locator))
            return True
        except TimeoutException:
            return False


    def go_back(self):
        self.driver.back()


    def get_elements(self, locator: tuple):
        elements = self.wait.until(EC.presence_of_all_elements_located(locator))
        return elements


    def get_element(self, locator: tuple):
        element = self.wait.until(EC.presence_of_element_located(locator))
        return element


    def wait_until_gone(self, locator: tuple):
        try:
            self.wait.until(EC.invisibility_of_element_located(locator))
        except TimeoutException:
            raise Exception(f" Framework Error: 10 seconds passed and element stayed on screen. {locator}") from None


    def scroll(self, locator, max_scrolls):
        container = self.get_element(locator)
        can_scroll_more = True
        scroll_count = 0

        while can_scroll_more and scroll_count < max_scrolls:
            can_scroll_more = self.driver.execute_script("mobile: scrollGesture", {
                "elementId": container.id,
                "direction": "down",
                "percent": 0.75,
            })
            scroll_count += 1
        return not can_scroll_more


    def scroll_to_element(self, container_locator, target_locator):
        scroll_count = 0
        container = self.get_element(container_locator)
        while not self.element_exists(target_locator) and scroll_count < 20:
            self.driver.execute_script("mobile: scrollGesture", {
                "elementId": container.id,
                "direction": "down",
                "percent": 0.75,
            })
            scroll_count += 1
        return self.element_exists(target_locator)

