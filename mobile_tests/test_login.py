# test_login.py
import pytest

from login_page import LoginPage


def test_get_in_login_page(driver):
    log_in_page = LoginPage(driver)
    log_in_page.go_to_login_page()
    assert log_in_page.is_login_page_displayed(), "Login page did not open"


@pytest.mark.parametrize("email",["bod@example.com", "visual@example.com"])
def test_login_approved_credentials(driver, email):
    password = "10203040"
    log_in_page = LoginPage(driver)
    log_in_page.go_to_login_page()
    log_in_page.login(email,password)
    log_in_page.open_side_menu()
    assert log_in_page.is_logout_displayed(), "Log out is not displayed in the menu"