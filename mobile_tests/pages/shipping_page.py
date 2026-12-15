# shipping_page.py
from appium.webdriver.common.appiumby import AppiumBy
from appium.webdriver.webdriver import WebDriver
from pages.base_page import BasePage

FULLNAME_TEXT_LOCATOR = (AppiumBy.ID, "com.saucelabs.mydemoapp.android:id/fullNameET")
ADDRESS_TEXT_LOCATOR = (AppiumBy.ID, "com.saucelabs.mydemoapp.android:id/address1ET")
CITY_TEXT_LOCATOR = (AppiumBy.ID, "com.saucelabs.mydemoapp.android:id/cityET")
STATE_TEXT_LOCATOR = (AppiumBy.ID, "com.saucelabs.mydemoapp.android:id/stateET")
ZIP_CODE_TEXT_LOCATOR = (AppiumBy.ID, "com.saucelabs.mydemoapp.android:id/zipET")
COUNTRY_TEXT_LOCATOR = (AppiumBy.ID, "com.saucelabs.mydemoapp.android:id/countryET")

TO_PAYMENT_BUTTON_LOCATOR = (AppiumBy.ID, "com.saucelabs.mydemoapp.android:id/paymentBtn")


class ShippingPage(BasePage):
    def __init__(self, driver: WebDriver):
        super().__init__(driver)

    def enter_shipping_details(self, fullname, address, city, state, zip_code, country):
        self.get_element(FULLNAME_TEXT_LOCATOR).send_keys(fullname)
        self.get_element(ADDRESS_TEXT_LOCATOR).send_keys(address)
        self.get_element(CITY_TEXT_LOCATOR).send_keys(city)
        self.get_element(STATE_TEXT_LOCATOR).send_keys(state)
        self.get_element(ZIP_CODE_TEXT_LOCATOR).send_keys(zip_code)
        self.get_element(COUNTRY_TEXT_LOCATOR).send_keys(country)


    def go_to_payment(self):
        self.click_element(TO_PAYMENT_BUTTON_LOCATOR)
