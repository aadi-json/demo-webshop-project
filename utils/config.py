"""Environment-driven framework configuration."""

import os
from dataclasses import dataclass


def _as_bool(value: str) -> bool:
    return value.strip().lower() in {"1", "true", "yes", "on"}


@dataclass(frozen=True)
class Settings:
    base_url: str = os.getenv("BASE_URL", "https://demowebshop.tricentis.com")
    browser: str = os.getenv("BROWSER", "chromium")
    headless: bool = _as_bool(os.getenv("HEADLESS", "true"))
    slow_mo: int = int(os.getenv("SLOW_MO", "0"))
    timeout_ms: int = int(os.getenv("TIMEOUT_MS", "15000"))


settings = Settings()
