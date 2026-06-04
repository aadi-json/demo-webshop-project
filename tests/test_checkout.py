"""End-to-end checkout scenario."""

import pytest
from playwright.sync_api import expect

from pages.cart_page import CartPage
from pages.checkout_page import CheckoutPage
from pages.home_page import HomePage
from pages.product_page import ProductPage


@pytest.mark.smoke
@pytest.mark.checkout
def test_complete_checkout_flow(page, registered_user, load_data):
    product = load_data("products.json")["existing_product"]
    address = load_data("users.json")["billing_address"]

    home = HomePage(page)
    home.open()
    home.search(product["name"])
    ProductPage(page).add_to_cart(product["name"])
    home.open_cart()

    cart = CartPage(page)
    expect(cart.row_for(product["name"])).to_be_visible()
    cart.checkout()

    checkout = CheckoutPage(page)
    checkout.complete_checkout(address)
    expect(checkout.success_title).to_contain_text(
        "Your order has been successfully processed"
    )
