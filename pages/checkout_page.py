"""Checkout page object."""

from playwright.sync_api import Page, expect

from pages.base_page import BasePage


class CheckoutPage(BasePage):
    def __init__(self, page: Page) -> None:
        super().__init__(page)
        self.billing_country = page.locator("#BillingNewAddress_CountryId")
        self.billing_city = page.locator("#BillingNewAddress_City")
        self.billing_address = page.locator("#BillingNewAddress_Address1")
        self.billing_zip = page.locator("#BillingNewAddress_ZipPostalCode")
        self.billing_phone = page.locator("#BillingNewAddress_PhoneNumber")
        self.billing_continue = page.locator(
            "#billing-buttons-container input[type='button']"
        )
        self.shipping_continue = page.locator(
            "#shipping-buttons-container input[type='button']"
        )
        self.shipping_method_continue = page.locator(
            "#shipping-method-buttons-container input[type='button']"
        )
        self.payment_method_continue = page.locator(
            "#payment-method-buttons-container input[type='button']"
        )
        self.payment_info_continue = page.locator(
            "#payment-info-buttons-container input[type='button']"
        )
        self.confirm_button = page.locator(
            "#confirm-order-buttons-container input[type='button']"
        )
        self.success_title = page.locator(".section.order-completed .title")

    def complete_billing_address(self, address: dict[str, str]) -> None:
        expect(self.billing_country).to_be_visible()
        self.billing_country.select_option(label=address["country"])
        self.fill(self.billing_city, address["city"])
        self.fill(self.billing_address, address["address1"])
        self.fill(self.billing_zip, address["zip"])
        self.fill(self.billing_phone, address["phone"])
        self.click(self.billing_continue)

    def complete_checkout(self, address: dict[str, str]) -> None:
        self.complete_billing_address(address)
        expect(self.shipping_continue).to_be_visible()
        self.click(self.shipping_continue)
        expect(self.shipping_method_continue).to_be_visible()
        self.click(self.shipping_method_continue)
        expect(self.payment_method_continue).to_be_visible()
        self.click(self.payment_method_continue)
        expect(self.payment_info_continue).to_be_visible()
        self.click(self.payment_info_continue)
        expect(self.confirm_button).to_be_visible()
        self.click(self.confirm_button)
