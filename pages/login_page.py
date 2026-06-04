"""Login page object."""

from playwright.sync_api import Page

from pages.base_page import BasePage


class LoginPage(BasePage):
    def __init__(self, page: Page) -> None:
        super().__init__(page)
        self.email = page.locator("#Email")
        self.password = page.locator("#Password")
        self.login_button = page.locator("input.login-button")
        self.validation_summary = page.locator(".validation-summary-errors")
        self.email_error = page.locator("#Email-error")

    def open_login(self) -> None:
        self.open("/login")

    def login(self, email: str, password: str) -> None:
        self.fill(self.email, email)
        self.fill(self.password, password)
        self.click(self.login_button)
