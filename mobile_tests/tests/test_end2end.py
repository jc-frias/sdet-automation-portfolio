# test_end2end.py


from pages.login_page import LoginPage
from pages.catalog_page import CatalogPage
from pages.product_details_page import ProductDetailsPage
from pages.cart_page import CartPage
from pages.shipping_page import ShippingPage
from pages.payment_page import PaymentPage
from pages.checkout_page import CheckoutPage
from pages.cart_after_checkout_page import CartAfterCheckoutPage

def test_purchase_a_product(driver):
    log_in_page = LoginPage(driver)
    log_in_page.go_to_login_page()
    log_in_page.login("bod@example.com","10203040")

    catalog_page = CatalogPage(driver)
    catalog_page.open_product(0)

    product_details_page = ProductDetailsPage(driver)
    product_details_page.add_product_to_cart()
    product_details_page.open_cart()

    cart_page = CartPage(driver)
    cart_page.proceed_to_checkout()

    shipping_page = ShippingPage(driver)
    shipping_page.enter_shipping_details("Carlos Frias", "Arbol 2454", "Monterrey", "Nuevo Leon", "45645", "Mexico")
    shipping_page.go_to_payment()

    payment_page = PaymentPage(driver)
    payment_page.enter_payment_details("Carlos Frias", "4444555566661111", "1135", "123")
    payment_page.go_to_review_order()

    checkout_page = CheckoutPage(driver)
    checkout_page.place_order()

    cart_after_checkout_page = CartAfterCheckoutPage(driver)
    checkout_message = cart_after_checkout_page.verify_checkout_message()
    expected_checkout_message = "Checkout Complete"
    assert checkout_message == expected_checkout_message, f"Unexpected checkout message got:{checkout_message}, Expected: {expected_checkout_message}"