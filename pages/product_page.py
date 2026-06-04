"""Search results and product details page object."""

from playwright.sync_api import Locator, Page

from pages.base_page import BasePage


class ProductPage(BasePage):
    def __init__(self, page: Page) -> None:
        super().__init__(page)
        self.no_results = page.locator(".search-results .result")
        self.product_title = page.locator(".product-name h1")

    def product_card(self, product_name: str) -> Locator:
        exact_title = self.page.get_by_role("link", name=product_name, exact=True)
        return self.page.locator(".product-item").filter(has=exact_title)

    def open_product(self, product_name: str) -> None:
        self.product_card(product_name).get_by_role(
            "link", name=product_name, exact=True
        ).click()

    def add_to_cart(self, product_name: str) -> None:
        card = self.product_card(product_name)
        card.locator("input[value='Add to cart']").click()
        self.page.locator(".bar-notification.success").wait_for(state="visible")

    def add_to_wishlist_from_details(self) -> None:
        self.page.locator("input[id^='add-to-wishlist-button-']").click()
        self.page.locator(".bar-notification.success").wait_for(state="visible")

    def has_wishlist_action(self) -> bool:
        return self.page.locator("input[id^='add-to-wishlist-button-']").count() > 0
