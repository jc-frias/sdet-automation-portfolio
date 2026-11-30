# login_page.py
from appium.webdriver.common.appiumby import AppiumBy
from base_page import BasePage
from appium.webdriver.webdriver import WebDriver

SIDE_MENU_RESOURCE_ID = "com.saucelabs.mydemoapp.android:id/menuIV"
SIDE_MENU_LOCATOR = (AppiumBy.ID, SIDE_MENU_RESOURCE_ID)
LOG_IN_MENU_ID = 'Login Menu Item'
LOGIN_MENU_LOCATOR = (AppiumBy.ACCESSIBILITY_ID, LOG_IN_MENU_ID)

USERNAME_RESOURCE_ID = "com.saucelabs.mydemoapp.android:id/nameET"
USERNAME_LOCATOR = (AppiumBy.ID, USERNAME_RESOURCE_ID)
PASSWORD_RESOURCE_ID = "com.saucelabs.mydemoapp.android:id/passwordET"
PASSWORD_LOCATOR = (AppiumBy.ID, PASSWORD_RESOURCE_ID)
LOGIN_RESOURCE_ID = "com.saucelabs.mydemoapp.android:id/loginBtn"
LOGIN_LOCATOR = (AppiumBy.ID, LOGIN_RESOURCE_ID)

LOGIN_WORD_TEXT = "com.saucelabs.mydemoapp.android:id/loginTV"
LOGIN_WORD_LOCATOR = (AppiumBy.ID, LOGIN_WORD_TEXT)


class LoginPage(BasePage):
    def __init__(self, driver: WebDriver):
        super().__init__(driver)


    def go_to_login_page(self):
        side_menu = self.get_element(SIDE_MENU_LOCATOR)
        side_menu.click()
        log_in_menu = self.get_element(LOGIN_MENU_LOCATOR)
        log_in_menu.click()


    def enter_username(self, username):
        username_textbox = self.get_element(USERNAME_LOCATOR)
        username_textbox.send_keys(username)


    def enter_password(self, password):
        password_textbox = self.get_element(PASSWORD_LOCATOR)
        password_textbox.send_keys(password)


    def click_login(self):
        login = self.get_element(LOGIN_LOCATOR)
        login.click()


    def is_login_page_displayed(self):
        element_exist = self.is_displayed(LOGIN_WORD_LOCATOR)
        return element_exist