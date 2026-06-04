"""Registration page object."""

from playwright.sync_api import Page

from pages.base_page import BasePage


class RegisterPage(BasePage):
    def __init__(self, page: Page) -> None:
        super().__init__(page)
        self.gender_male = page.locator("#gender-male")
        self.first_name = page.locator("#FirstName")
        self.last_name = page.locator("#LastName")
        self.email = page.locator("#Email")
        self.password = page.locator("#Password")
        self.confirm_password = page.locator("#ConfirmPassword")
        self.register_button = page.locator("#register-button")
        self.result = page.locator(".result")
        self.validation_summary = page.locator(".validation-summary-errors")
        self.field_errors = page.locator(".field-validation-error")

    def open_registration(self) -> None:
        self.open("/register")

    def register(
        self,
        first_name: str,
        last_name: str,
        email: str,
        password: str,
        confirm_password: str | None = None,
    ) -> None:
        self.click(self.gender_male)
        self.fill(self.first_name, first_name)
        self.fill(self.last_name, last_name)
        self.fill(self.email, email)
        self.fill(self.password, password)
        self.fill(self.confirm_password, confirm_password or password)
        self.click(self.register_button)
