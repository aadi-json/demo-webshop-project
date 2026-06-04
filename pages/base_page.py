"""Base page with reusable browser interactions."""

from playwright.sync_api import Locator, Page, expect

from utils.config import settings
from utils.logger import get_logger


class BasePage:
    """Common behavior shared by every page object."""

    def __init__(self, page: Page) -> None:
        self.page = page
        self.log = get_logger(self.__class__.__name__)

    def open(self, path: str = "/") -> None:
        url = f"{settings.base_url.rstrip('/')}/{path.lstrip('/')}"
        self.log.info("Opening %s", url)
        self.page.goto(url, wait_until="domcontentloaded")

    def click(self, locator: Locator) -> None:
        locator.click()

    def fill(self, locator: Locator, value: str) -> None:
        locator.fill(value)

    def text(self, locator: Locator) -> str:
        return locator.inner_text().strip()

    def expect_visible(self, locator: Locator) -> None:
        expect(locator).to_be_visible()

    def expect_text(self, locator: Locator, value: str) -> None:
        expect(locator).to_contain_text(value)
