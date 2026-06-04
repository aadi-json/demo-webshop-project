"""Registration scenarios."""

import pytest
from playwright.sync_api import expect

from pages.register_page import RegisterPage


@pytest.mark.smoke
def test_register_with_valid_details(page, unique_user):
    register = RegisterPage(page)
    register.open_registration()
    register.register(
        unique_user["first_name"],
        unique_user["last_name"],
        unique_user["email"],
        unique_user["password"],
    )
    expect(register.result).to_contain_text("Your registration completed")


@pytest.mark.regression
@pytest.mark.parametrize(
    ("email", "confirm_password", "expected"),
    [
        ("invalid-email", None, "Wrong email"),
        ("valid@example.com", "DifferentPass123!", "The password and confirmation password do not match"),
    ],
)
def test_register_rejects_invalid_details(page, unique_user, email, confirm_password, expected):
    register = RegisterPage(page)
    register.open_registration()
    register.register(
        unique_user["first_name"],
        unique_user["last_name"],
        email,
        unique_user["password"],
        confirm_password,
    )
    expect(page.locator("body")).to_contain_text(expected)


@pytest.mark.regression
def test_register_requires_mandatory_fields(page):
    register = RegisterPage(page)
    register.open_registration()
    register.register_button.click()
    expect(register.field_errors).to_have_count(5)


@pytest.mark.regression
def test_register_rejects_existing_email(page, load_data):
    user = load_data("users.json")["existing_user"]
    register = RegisterPage(page)
    register.open_registration()
    register.register(
        user["first_name"], user["last_name"], user["email"], user["password"]
    )
    expect(register.validation_summary).to_contain_text("The specified email already exists")


@pytest.mark.regression
@pytest.mark.parametrize("password", ["1", "12", "123", "1234", "12345"])
def test_register_rejects_passwords_below_minimum_length(page, unique_user, password):
    register = RegisterPage(page)
    register.open_registration()
    register.register(
        unique_user["first_name"],
        unique_user["last_name"],
        unique_user["email"],
        password,
    )
    expect(page.locator("body")).to_contain_text(
        "The password should have at least 6 characters"
    )


@pytest.mark.regression
@pytest.mark.parametrize(
    ("password", "confirmation"),
    [
        ("StrongPass123!", "StrongPass124!"),
        ("PasswordOne1!", "PasswordTwo2!"),
        ("abcdef", "abcdeg"),
        ("123456", "123457"),
        ("CaseSensitive1!", "casesensitive1!"),
        ("WithSpace 1!", "WithSpace1!"),
        ("Symbols#123", "Symbols@123"),
        ("LongPasswordValue123!", "LongPasswordValue124!"),
    ],
)
def test_register_rejects_password_confirmation_mismatch(
    page, unique_user, password, confirmation
):
    register = RegisterPage(page)
    register.open_registration()
    register.register(
        unique_user["first_name"],
        unique_user["last_name"],
        unique_user["email"],
        password,
        confirmation,
    )
    expect(page.locator("body")).to_contain_text(
        "The password and confirmation password do not match"
    )
