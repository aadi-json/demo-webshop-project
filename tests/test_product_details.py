"""Product details coverage across the catalog."""

import pytest
from playwright.sync_api import expect

from pages.home_page import HomePage
from pages.product_page import ProductPage
from utils.data_loader import load_test_data

PRODUCTS = load_test_data("products.json")["product_detail_catalog"]


@pytest.mark.regression
@pytest.mark.parametrize("product_name", PRODUCTS)
def test_product_details_title(page, product_name):
    home = HomePage(page)
    home.open()
    home.search(product_name)
    product = ProductPage(page)
    product.open_product(product_name)
    expect(product.product_title).to_have_text(product_name)
