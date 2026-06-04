"""Product search scenarios."""

import pytest
from playwright.sync_api import expect

from pages.home_page import HomePage
from pages.product_page import ProductPage
from utils.data_loader import load_test_data

PRODUCTS = load_test_data("products.json")


@pytest.mark.smoke
@pytest.mark.parametrize(
    "product_name",
    PRODUCTS["searchable_products"],
)
def test_search_existing_product(page, product_name):
    home = HomePage(page)
    home.open()
    home.search(product_name)
    expect(ProductPage(page).product_card(product_name)).to_be_visible()


@pytest.mark.regression
@pytest.mark.parametrize(
    "search_term",
    PRODUCTS["non_existing_searches"],
)
def test_search_non_existing_product(page, search_term):
    home = HomePage(page)
    home.open()
    home.search(search_term)
    expect(ProductPage(page).no_results).to_contain_text("No products were found")
