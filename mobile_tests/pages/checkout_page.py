# checkout_page.py
from appium.webdriver.common.appiumby import AppiumBy
from appium.webdriver.webdriver import WebDriver
from pages.base_page import BasePage

ITEM_NAME_LOCATOR = (AppiumBy.ID, "com.saucelabs.mydemoapp.android:id/titleTV")
ITEM_PRICE_LOCATOR = (AppiumBy.ID, "com.saucelabs.mydemoapp.android:id/priceTV")



SHIPPING_COST_LOCATOR = (AppiumBy.ID, "com.saucelabs.mydemoapp.android:id/amountTV") # NEED TO SCROLL



PLACE_ORDER_LOCATOR = (AppiumBy.ID, "com.saucelabs.mydemoapp.android:id/paymentBtn")


class CheckoutPage(BasePage):
    def __init__(self, driver: WebDriver):
        super().__init__(driver)


    def place_order(self):
        self.click_element(PLACE_ORDER_LOCATOR)