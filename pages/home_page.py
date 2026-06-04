"""Home page object."""

from playwright.sync_api import Locator, Page

from pages.base_page import BasePage


class HomePage(BasePage):
    def __init__(self, page: Page) -> None:
        super().__init__(page)
        self.register_link = page.get_by_role("link", name="Register")
        self.login_link = page.get_by_role("link", name="Log in")
        self.logout_link = page.get_by_role("link", name="Log out")
        self.search_box = page.locator("#small-searchterms")
        self.search_button = page.locator("input.search-box-button")
        self.cart_link = page.locator("#topcartlink")
        self.wishlist_link = page.locator(".header-links a[href='/wishlist']")

    def search(self, product_name: str) -> None:
        self.fill(self.search_box, product_name)
        self.click(self.search_button)

    def open_cart(self) -> None:
        self.click(self.cart_link)

    def open_wishlist(self) -> None:
        self.click(self.wishlist_link)

    def header_link(self, name: str) -> Locator:
        return self.page.locator(".header-links").get_by_role("link", name=name)

    def category_link(self, name: str) -> Locator:
        return self.page.locator(".top-menu").get_by_role("link", name=name, exact=True)

    def footer_link(self, name: str) -> Locator:
        return self.page.locator(".footer").get_by_role("link", name=name, exact=True)
