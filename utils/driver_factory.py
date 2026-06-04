"""Browser creation helpers."""

from playwright.sync_api import Browser, Playwright

from utils.config import settings


def create_browser(playwright: Playwright) -> Browser:
    browser_type = getattr(playwright, settings.browser, None)
    if browser_type is None:
        raise ValueError(
            f"Unsupported browser '{settings.browser}'. Use chromium, firefox, or webkit."
        )
    return browser_type.launch(headless=settings.headless, slow_mo=settings.slow_mo)
