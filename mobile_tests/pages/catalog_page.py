# catalog_page.py

from appium.webdriver.common.appiumby import AppiumBy
from pages.base_page import BasePage
from appium.webdriver.webdriver import WebDriver

ELEMENT_CLICKABLE = "com.saucelabs.mydemoapp.android:id/productIV"
PRODUCTS = (AppiumBy.ID, ELEMENT_CLICKABLE)
ELEMENT_TEXT = "com.saucelabs.mydemoapp.android:id/titleTV"
PRODUCTS_NAME = (AppiumBy.ID, ELEMENT_TEXT)
CART_RESOURCE_ID = "com.saucelabs.mydemoapp.android:id/cartIV"
CART_ELEMENT = (AppiumBy.ID, CART_RESOURCE_ID)
SCROLL_RESOURCE_ID = "com.saucelabs.mydemoapp.android:id/scrollView"
SCROLL_LOCATOR = (AppiumBy.ID, SCROLL_RESOURCE_ID)


REVIEW_TEXT_ELEMENT = "com.saucelabs.mydemoapp.android:id/sortTV"
REVIEW_TEXT_LOCATOR = (AppiumBy.ID, REVIEW_TEXT_ELEMENT)

REVIEW_CONTINUE_BUTTON = "com.saucelabs.mydemoapp.android:id/closeBt"
REVIEW_CONTINUE_LOCATOR = (AppiumBy.ID, REVIEW_CONTINUE_BUTTON)

class CatalogPage(BasePage):
    def __init__(self, driver: WebDriver):
        super().__init__(driver)

    def open_product(self, index):
        products = self.get_elements(PRODUCTS)
        product = products[index]
        product.click()

    def get_product_name(self, index):
        names = self.get_elements(PRODUCTS_NAME)
        name = names[index]
        return name.text

    def open_cart(self):
        self.click_element(CART_ELEMENT)

    def scroll_catalog(self, max_scrolls=20):
        bottom_reached = self.scroll(SCROLL_LOCATOR, max_scrolls)
        return bottom_reached

    def scroll_to_product(self, name):
        product_locator = (AppiumBy.ANDROID_UIAUTOMATOR, f'new UiSelector().text("{name}")')
        found = self.scroll_to_element(SCROLL_LOCATOR, product_locator)
        return found

    def open_product_by_name(self, name):
        locator = (AppiumBy.XPATH, f'//android.widget.TextView[@text="{name}"]/../android.widget.ImageView[@content-desc="Product Image"]')
        self.scroll_to_element(SCROLL_LOCATOR, locator)
        self.click_element(locator)


    def submit_review(self, product_index, number_of_stars):
        star_element = f"com.saucelabs.mydemoapp.android:id/start{number_of_stars}IV"
        stars_locator = (AppiumBy.ID, star_element)
        stars = self.get_elements(stars_locator)
        star = stars[product_index]
        star.click()

    def review_pop_appears(self):
        return self.is_displayed(REVIEW_TEXT_LOCATOR)


    def review_pop_up_closes(self):
        self.click_element(REVIEW_CONTINUE_LOCATOR)
        return self.is_gone(REVIEW_CONTINUE_LOCATOR)