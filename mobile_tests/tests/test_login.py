# test_login.py
import pytest
from data.test_data import VALID_USER, SECOND_VALID_USER, LOCKED_USER, INVALID_USER

from pages.login_page import LoginPage


def test_get_in_login_page(driver):
    log_in_page = LoginPage(driver)
    log_in_page.go_to_login_page()
    assert log_in_page.is_login_page_displayed(), "Login page did not open"


@pytest.mark.smoke
@pytest.mark.parametrize("email, password",[
    (VALID_USER["email"], VALID_USER["password"]),
    (SECOND_VALID_USER["email"], SECOND_VALID_USER["password"])])
def test_login_approved_credentials(driver, email, password):
    log_in_page = LoginPage(driver)
    log_in_page.go_to_login_page()
    log_in_page.login(email,password)
    log_in_page.open_side_menu()
    assert log_in_page.is_logout_displayed(), "Log out is not displayed in the menu"


@pytest.mark.parametrize("username, password, field, expected_message",[
    (LOCKED_USER["email"], LOCKED_USER["password"], "password", "Sorry this user has been locked out."),
    ("", VALID_USER["password"], "username", "Username is required"),
    (VALID_USER["email"], "", "password", "Enter Password"),
    ("","", "username", "Username is required")])
def test_login_locked_user(driver,username, password, field, expected_message):
    log_in_page = LoginPage(driver)
    log_in_page.go_to_login_page()
    log_in_page.enter_username(username)
    log_in_page.enter_password(password)
    log_in_page.tap_login()
    actual_error_message = log_in_page.get_error_message(field)
    assert actual_error_message == expected_message, f"Unexpected error message, got: '{actual_error_message}', Expected: '{expected_message}'"


@pytest.mark.xfail(reason="App allows login with invalid credentials", strict=True)
def test_login_with_invalid_credentials(driver):
    log_in_page = LoginPage(driver)
    log_in_page.go_to_login_page()
    log_in_page.enter_username(INVALID_USER["email"])
    log_in_page.enter_password(INVALID_USER["password"])
    log_in_page.tap_login()
    assert not log_in_page.has_left_login_page(), "App allows to login with invalid credentials"