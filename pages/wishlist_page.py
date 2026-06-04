"""Wishlist page object."""

from playwright.sync_api import Locator, Page

from pages.base_page import BasePage


class WishlistPage(BasePage):
    def __init__(self, page: Page) -> None:
        super().__init__(page)
        self.rows = page.locator(".cart tbody tr")
        self.update_button = page.locator("input[name='updatecart']")
        self.empty_message = page.locator(".wishlist-content")

    def row_for(self, product_name: str) -> Locator:
        return self.rows.filter(has_text=product_name)

    def remove_product(self, product_name: str) -> None:
        self.row_for(product_name).locator("input[name='removefromcart']").check()
        self.click(self.update_button)
