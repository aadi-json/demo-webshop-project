"""Global PyTest fixtures and hooks."""

from datetime import datetime
from pathlib import Path
from uuid import uuid4

import pytest
from playwright.sync_api import Browser, BrowserContext, Page, sync_playwright

from pages.register_page import RegisterPage
from utils.config import settings
from utils.data_loader import load_test_data
from utils.driver_factory import create_browser
from utils.logger import get_logger
from utils.screenshot_util import capture_screenshot

log = get_logger("test-run")


@pytest.fixture(scope="session")
def browser() -> Browser:
    with sync_playwright() as playwright:
        instance = create_browser(playwright)
        yield instance
        instance.close()


@pytest.fixture()
def context(browser: Browser) -> BrowserContext:
    instance = browser.new_context(base_url=settings.base_url)
    instance.set_default_timeout(settings.timeout_ms)
    yield instance
    instance.close()


@pytest.fixture()
def page(context: BrowserContext) -> Page:
    return context.new_page()


@pytest.fixture(scope="session")
def load_data():
    return load_test_data


@pytest.fixture()
def unique_user(load_data) -> dict[str, str]:
    user = load_data("users.json")["valid_user"].copy()
    stamp = datetime.now().strftime("%Y%m%d%H%M%S")
    user["email"] = f"portfolio.qa.{stamp}.{uuid4().hex[:6]}@example.com"
    return user


@pytest.fixture()
def registered_user(page: Page, unique_user: dict[str, str]) -> dict[str, str]:
    register = RegisterPage(page)
    register.open_registration()
    register.register(
        unique_user["first_name"],
        unique_user["last_name"],
        unique_user["email"],
        unique_user["password"],
    )
    register.expect_text(register.result, "Your registration completed")
    return unique_user


@pytest.hookimpl(hookwrapper=True)
def pytest_runtest_makereport(item, call):
    outcome = yield
    report = outcome.get_result()
    if report.when != "call" or not report.failed:
        return

    page = item.funcargs.get("page")
    if page and not page.is_closed():
        path = capture_screenshot(page, item.nodeid)
        log.error("Failure screenshot saved to %s", path)


def pytest_configure(config) -> None:
    Path("reports").mkdir(exist_ok=True)
    Path("screenshots").mkdir(exist_ok=True)
