# test_end2end.py


from pages.login_page import LoginPage
from pages.catalog_page import CatalogPage
from pages.product_details_page import ProductDetailsPage
from pages.cart_page import CartPage
from pages.shipping_page import ShippingPage
from pages.payment_page import PaymentPage
from pages.checkout_page import CheckoutPage
from pages.cart_after_checkout_page import CartAfterCheckoutPage
from data.test_data import VALID_USER, SHIPPING_ADDRESS, PAYMENT_CARD

def test_purchase_a_product(driver):
    log_in_page = LoginPage(driver)
    log_in_page.go_to_login_page()
    log_in_page.login(VALID_USER["email"], VALID_USER["password"])

    catalog_page = CatalogPage(driver)
    catalog_page.open_product(0)

    product_details_page = ProductDetailsPage(driver)
    product_details_page.add_product_to_cart()
    product_details_page.open_cart()

    cart_page = CartPage(driver)
    cart_page.proceed_to_checkout()

    shipping_page = ShippingPage(driver)
    shipping_page.enter_shipping_details(SHIPPING_ADDRESS["name"], SHIPPING_ADDRESS["address"], SHIPPING_ADDRESS["city"],
                                         SHIPPING_ADDRESS["state"], SHIPPING_ADDRESS["zip_code"], SHIPPING_ADDRESS["country"])
    shipping_page.go_to_payment()

    payment_page = PaymentPage(driver)
    payment_page.enter_payment_details(PAYMENT_CARD["name"], PAYMENT_CARD["card_number"], PAYMENT_CARD["exp_date"], PAYMENT_CARD["security_code"])
    payment_page.go_to_review_order()

    checkout_page = CheckoutPage(driver)
    checkout_page.place_order()

    cart_after_checkout_page = CartAfterCheckoutPage(driver)
    checkout_message = cart_after_checkout_page.verify_checkout_message()
    expected_checkout_message = "Checkout Complete"
    assert checkout_message == expected_checkout_message, f"Unexpected checkout message got:{checkout_message}, Expected: {expected_checkout_message}"