# login_page.py
from appium.webdriver.common.appiumby import AppiumBy
from pages.base_page import BasePage
from appium.webdriver.webdriver import WebDriver

SIDE_MENU_RESOURCE_ID = "View menu"
SIDE_MENU_LOCATOR = (AppiumBy.ACCESSIBILITY_ID, SIDE_MENU_RESOURCE_ID)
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

LOGOUT_MENU_ID = "Logout Menu Item"
LOGOUT_MENU_LOCATOR = (AppiumBy.ACCESSIBILITY_ID, LOGOUT_MENU_ID)

LOGIN_ERRORS = {"username": "com.saucelabs.mydemoapp.android:id/nameErrorTV", "password": "com.saucelabs.mydemoapp.android:id/passwordErrorTV"}



class LoginPage(BasePage):
    def __init__(self, driver: WebDriver):
        super().__init__(driver)


    def open_side_menu(self):
        self.click_element(SIDE_MENU_LOCATOR)


    def go_to_login_page(self):
        self.open_side_menu()
        log_in_menu = self.get_element(LOGIN_MENU_LOCATOR)
        log_in_menu.click()


    def enter_username(self, username):
        username_textbox = self.get_element(USERNAME_LOCATOR)
        username_textbox.send_keys(username)


    def enter_password(self, password):
        password_textbox = self.get_element(PASSWORD_LOCATOR)
        password_textbox.send_keys(password)


    def tap_login(self):
        login = self.get_element(LOGIN_LOCATOR)
        login.click()


    def login(self, username, password):
        self.enter_username(username)
        self.enter_password(password)
        self.tap_login()
        self.wait_until_gone(LOGIN_LOCATOR)


    def is_login_page_displayed(self):
        element_exist = self.is_displayed(LOGIN_WORD_LOCATOR)
        return element_exist


    def is_logout_displayed(self):
        element_exist = self.is_displayed(LOGOUT_MENU_LOCATOR)
        return element_exist


    def get_error_message(self, field):
        error_message = self.get_text((AppiumBy.ID, LOGIN_ERRORS[field]))
        return error_message


    def has_left_login_page(self):
        left_login = self.is_gone(LOGIN_LOCATOR)
        return left_login