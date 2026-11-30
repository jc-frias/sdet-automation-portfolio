# test_login.py

from login_page import LoginPage


def test_get_in_login_page(driver):
    log_in_page = LoginPage(driver)
    log_in_page.go_to_login_page()
    assert log_in_page.is_login_page_displayed(), "Login page did not open"


def test_login_approved_credentials(driver):
    log_in_page = LoginPage(driver)
    log_in_page.go_to_login_page()
    log_in_page.enter_username("bod@example.com")
    log_in_page.enter_password("10203040")
    log_in_page.click_login()