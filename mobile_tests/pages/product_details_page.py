# product_details_page.py
from appium.webdriver.common.appiumby import AppiumBy
from appium.webdriver.webdriver import WebDriver
from pages.base_page import BasePage

NAME_ELEMENT = "com.saucelabs.mydemoapp.android:id/productTV"
PRODUCT_NAME = (AppiumBy.ID, NAME_ELEMENT)


ADD_TO_CART = "com.saucelabs.mydemoapp.android:id/cartBt"
ADD_TO_CART_LOCATOR = (AppiumBy.ID, ADD_TO_CART)

GO_TO_CART = "com.saucelabs.mydemoapp.android:id/cartIV"
GO_TO_CART_LOCATOR = (AppiumBy.ID, GO_TO_CART)

class ProductDetailsPage(BasePage):
    def __init__(self, driver: WebDriver):
        super().__init__(driver)


    def get_product_name(self):
        return self.get_text(PRODUCT_NAME)


    def add_product_to_cart(self):
        self.click_element(ADD_TO_CART_LOCATOR)


    def open_cart(self):
        self.click_element(GO_TO_CART_LOCATOR)