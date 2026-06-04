"""Shopping cart scenarios."""

import pytest
from playwright.sync_api import expect

from pages.cart_page import CartPage
from pages.home_page import HomePage
from pages.product_page import ProductPage


def add_product_to_cart(page, product_name: str) -> None:
    home = HomePage(page)
    home.open()
    home.search(product_name)
    ProductPage(page).add_to_cart(product_name)
    home.open_cart()


@pytest.mark.smoke
def test_add_product_to_cart(page, load_data):
    product = load_data("products.json")["existing_product"]
    add_product_to_cart(page, product["name"])
    cart = CartPage(page)
    expect(cart.row_for(product["name"])).to_be_visible()
    expect(cart.row_for(product["name"]).locator(".product-unit-price")).to_contain_text(
        product["price"]
    )
    expect(HomePage(page).cart_link).to_contain_text("(1)")


@pytest.mark.regression
def test_update_cart_quantity(page, load_data):
    product = load_data("products.json")["existing_product"]
    add_product_to_cart(page, product["name"])
    cart = CartPage(page)
    cart.update_quantity(product["name"], 2)
    expect(cart.row_for(product["name"]).locator("input.qty-input")).to_have_value("2")
    expect(HomePage(page).cart_link).to_contain_text("(2)")


@pytest.mark.regression
def test_remove_product_from_cart(page, load_data):
    product = load_data("products.json")["existing_product"]
    add_product_to_cart(page, product["name"])
    cart = CartPage(page)
    cart.remove_product(product["name"])
    expect(cart.empty_message).to_contain_text("Your Shopping Cart is empty")
