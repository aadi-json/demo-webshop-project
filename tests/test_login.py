"""Login scenarios."""

import pytest
from playwright.sync_api import expect

from pages.home_page import HomePage
from pages.login_page import LoginPage


@pytest.mark.smoke
def test_login_with_valid_credentials(page, registered_user):
    home = HomePage(page)
    home.logout_link.click()
    login = LoginPage(page)
    login.open_login()
    login.login(registered_user["email"], registered_user["password"])
    expect(page.locator(".header-links")).to_contain_text(registered_user["email"])


@pytest.mark.regression
@pytest.mark.parametrize(
    ("email", "password", "message"),
    [
        ("not-a-user@example.com", "WrongPass123!", "Login was unsuccessful"),
        ("admin@yourstore.com", "WrongPass123!", "Login was unsuccessful"),
        ("", "", "No customer account found"),
    ],
)
def test_login_rejects_invalid_credentials(page, email, password, message):
    login = LoginPage(page)
    login.open_login()
    login.login(email, password)
    expect(page.locator("body")).to_contain_text(message)


@pytest.mark.regression
@pytest.mark.parametrize(
    ("email", "password"),
    [
        ("unknown.user.01@example.com", "StrongPass123!"),
        ("unknown.user.02@example.com", "StrongPass123!"),
        ("unknown.user.03@example.com", "StrongPass123!"),
        ("unknown.user.04@example.com", "StrongPass123!"),
        ("unknown.user.05@example.com", "StrongPass123!"),
        ("unknown.user.06@example.com", "StrongPass123!"),
        ("unknown.user.07@example.com", "StrongPass123!"),
        ("unknown.user.08@example.com", "StrongPass123!"),
        ("unknown.user.09@example.com", "StrongPass123!"),
        ("unknown.user.10@example.com", "StrongPass123!"),
        ("unknown+alias@example.com", "StrongPass123!"),
        ("UNKNOWN.USER@example.com", "StrongPass123!"),
        ("unknown.user@sub.example.com", "StrongPass123!"),
        ("unknown_user@example.com", "StrongPass123!"),
        ("unknown-user@example.com", "StrongPass123!"),
        ("unknown.user@example.co", "StrongPass123!"),
        ("unknown.user@example.org", "StrongPass123!"),
    ],
)
def test_login_rejects_unregistered_valid_email_formats(page, email, password):
    login = LoginPage(page)
    login.open_login()
    login.login(email, password)
    expect(login.validation_summary).to_contain_text("Login was unsuccessful")
