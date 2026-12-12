# test_end2end.py

import pytest


from login_page import LoginPage
from catalog_page import CatalogPage
from product_details_page import ProductDetailsPage
from cart_page import CartPage
from shipping_page import ShippingPage
from payment_page import PaymentPage
from checkout_page import CheckoutPage
from cart_after_checkout_page import CartAfterCheckoutPage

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
    assert checkout_message == "Checkout Complete", f"Unexpected checkout message got:{checkout_message}, Expected: Checkout Complete"