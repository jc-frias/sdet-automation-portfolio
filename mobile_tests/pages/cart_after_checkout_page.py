# cart_after_checkout_page.py
from appium.webdriver.common.appiumby import AppiumBy
from appium.webdriver.webdriver import WebDriver
from pages.base_page import BasePage


CHECKOUT_COMPLETE_LOCATOR = (AppiumBy.ID, "com.saucelabs.mydemoapp.android:id/completeTV")
THANK_YOU_TEXT_LOCATOR = (AppiumBy.ID, "com.saucelabs.mydemoapp.android:id/thankYouTV")
ORDER_INFO_LOCATOR = (AppiumBy.ID, "com.saucelabs.mydemoapp.android:id/orderTV")

CONTINUE_SHOPPING_LOCATOR = (AppiumBy.ID, "com.saucelabs.mydemoapp.android:id/shoopingBt")


class CartAfterCheckoutPage(BasePage):
    def __init__(self, driver: WebDriver):
        super().__init__(driver)


    def verify_checkout_message(self):
        return self.get_text(CHECKOUT_COMPLETE_LOCATOR)


    def continue_shopping(self):
        self.click_element(CONTINUE_SHOPPING_LOCATOR)