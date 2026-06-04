"""Shopping cart page object."""

from playwright.sync_api import Locator, Page

from pages.base_page import BasePage


class CartPage(BasePage):
    def __init__(self, page: Page) -> None:
        super().__init__(page)
        self.rows = page.locator(".cart tbody tr")
        self.update_button = page.locator("input[name='updatecart']")
        self.checkout_button = page.locator("#checkout")
        self.terms = page.locator("#termsofservice")
        self.empty_message = page.locator(".order-summary-content")

    def row_for(self, product_name: str) -> Locator:
        return self.rows.filter(has_text=product_name)

    def product_price(self, product_name: str) -> str:
        return self.text(self.row_for(product_name).locator(".product-unit-price"))

    def update_quantity(self, product_name: str, quantity: int) -> None:
        quantity_box = self.row_for(product_name).locator("input.qty-input")
        self.fill(quantity_box, str(quantity))
        self.click(self.update_button)

    def remove_product(self, product_name: str) -> None:
        self.row_for(product_name).locator("input[name='removefromcart']").check()
        self.click(self.update_button)

    def checkout(self) -> None:
        self.terms.check()
        self.click(self.checkout_button)
