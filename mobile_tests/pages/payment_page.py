# payment_page.py
from appium.webdriver.common.appiumby import AppiumBy
from appium.webdriver.webdriver import WebDriver
from pages.base_page import BasePage

FULLNAME_TEXT_LOCATOR = (AppiumBy.ID, "com.saucelabs.mydemoapp.android:id/nameET")
CARD_NUMBER_LOCATOR = (AppiumBy.ID, "com.saucelabs.mydemoapp.android:id/cardNumberET")
EXPIRATION_DATE_LOCATOR = (AppiumBy.ID, "com.saucelabs.mydemoapp.android:id/expirationDateET")
SECURITY_CODE_LOCATOR = (AppiumBy.ID, "com.saucelabs.mydemoapp.android:id/securityCodeET")


REVIEW_ORDER_LOCATOR = (AppiumBy.ID, "com.saucelabs.mydemoapp.android:id/paymentBtn")


class PaymentPage(BasePage):
    def __init__(self, driver: WebDriver):
        super().__init__(driver)


    def enter_payment_details(self, fullname, card, expiration, security_code):
        self.get_element(FULLNAME_TEXT_LOCATOR).send_keys(fullname)
        self.get_element(CARD_NUMBER_LOCATOR).send_keys(card)
        self.get_element(EXPIRATION_DATE_LOCATOR).send_keys(expiration)
        self.get_element(SECURITY_CODE_LOCATOR).send_keys(security_code)


    def go_to_review_order(self):
        self.click_element(REVIEW_ORDER_LOCATOR)