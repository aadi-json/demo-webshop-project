"""Header, category, and footer navigation coverage."""

import pytest
from playwright.sync_api import expect

from pages.home_page import HomePage
from utils.data_loader import load_test_data

NAVIGATION = load_test_data("navigation.json")


@pytest.mark.regression
@pytest.mark.parametrize(("name", "href"), NAVIGATION["header_links"])
def test_header_link_target(page, name, href):
    home = HomePage(page)
    home.open()
    expect(home.header_link(name)).to_have_attribute("href", href)


@pytest.mark.regression
@pytest.mark.parametrize(("name", "href"), NAVIGATION["category_links"])
def test_category_link_target(page, name, href):
    home = HomePage(page)
    home.open()
    expect(home.category_link(name)).to_have_attribute("href", href)


@pytest.mark.regression
@pytest.mark.parametrize(("name", "href"), NAVIGATION["footer_links"])
def test_footer_link_target(page, name, href):
    home = HomePage(page)
    home.open()
    expect(home.footer_link(name)).to_have_attribute("href", href)
