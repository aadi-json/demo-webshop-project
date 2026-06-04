"""Screenshot utilities."""

import re
from datetime import datetime
from pathlib import Path

from playwright.sync_api import Page


def capture_screenshot(page: Page, test_name: str) -> Path:
    Path("screenshots").mkdir(exist_ok=True)
    safe_name = re.sub(r"[^A-Za-z0-9_.-]+", "_", test_name)
    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
    path = Path("screenshots") / f"{safe_name}_{timestamp}.png"
    page.screenshot(path=str(path), full_page=True)
    return path
