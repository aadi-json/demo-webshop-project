"""Wishlist scenarios."""

import pytest
from playwright.sync_api import expect

from pages.home_page import HomePage
from pages.product_page import ProductPage
from pages.wishlist_page import WishlistPage


def add_product_to_wishlist(page, product_name: str) -> None:
    home = HomePage(page)
    home.open()
    home.search(product_name)
    product = ProductPage(page)
    product.open_product(product_name)
    if not product.has_wishlist_action():
        pytest.skip("Wishlist actions are disabled in the current Demo Web Shop catalog")
    product.add_to_wishlist_from_details()
    home.open_wishlist()


@pytest.mark.smoke
def test_add_product_to_wishlist(page, load_data):
    product = load_data("products.json")["wishlist_product"]
    add_product_to_wishlist(page, product["name"])
    expect(WishlistPage(page).row_for(product["name"])).to_be_visible()


@pytest.mark.regression
def test_remove_product_from_wishlist(page, load_data):
    product = load_data("products.json")["wishlist_product"]
    add_product_to_wishlist(page, product["name"])
    wishlist = WishlistPage(page)
    wishlist.remove_product(product["name"])
    expect(wishlist.empty_message).to_contain_text("The wishlist is empty")
