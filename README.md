# Demo Web Shop Test Automation

A production-style end-to-end UI automation framework for the
[Tricentis Demo Web Shop](https://demowebshop.tricentis.com/), built as a
Software Test Engineer portfolio project.

## Tech Stack

- Python 3.10+
- Playwright sync API
- PyTest
- Page Object Model
- JSON test data
- PyTest HTML reporting
- Python logging
- GitHub Actions

## Coverage

| Module | Scenarios |
| --- | --- |
| Registration | Valid registration, mandatory fields, invalid email, password mismatch, existing email |
| Login | Valid login, invalid email, invalid password, empty credentials |
| Search | Existing and non-existing products |
| Cart | Add, validate product and price, update quantity, remove |
| Wishlist | Add and remove product |
| Checkout | Billing, shipping, payment, confirmation, order success |

## Test Case Inventory

| Area | Test Cases |
| --- | ---: |
| Registration | 18 |
| Login | 21 |
| Product search | 20 |
| Product details | 14 |
| Header, category, and footer navigation | 21 |
| Shopping cart | 3 |
| Wishlist | 2 |
| Checkout | 1 |
| **Total** | **100** |

## Project Structure

```text
.
├── pages/                 # Page Object Model classes
├── tests/                 # PyTest scenarios
├── test_data/             # JSON-driven user and product data
├── utils/                 # Browser, config, logging, screenshot helpers
├── reports/               # HTML report and execution log output
├── screenshots/           # Failure screenshots
├── .github/workflows/     # CI pipeline
├── conftest.py            # Fixtures and failure hook
├── pytest.ini             # PyTest configuration and markers
└── requirements.txt
```

## Setup

```bash
python -m venv .venv
```

Activate the virtual environment, then install dependencies and the browser:

```bash
pip install -r requirements.txt
playwright install chromium
```

## Run Tests

Run the full suite:

```bash
pytest
```

Run smoke tests:

```bash
pytest -m smoke
```

Run in parallel:

```bash
pytest -n auto
```

Retry failures caused by transient demo-site behavior:

```bash
pytest --reruns 1 --reruns-delay 2
```

Run headed in a different browser:

```bash
HEADLESS=false BROWSER=firefox pytest -m smoke
```

On PowerShell:

```powershell
$env:HEADLESS="false"
$env:BROWSER="chromium"
pytest -m smoke
```

## Configuration

The framework reads these environment variables:

| Variable | Default | Purpose |
| --- | --- | --- |
| `BASE_URL` | `https://demowebshop.tricentis.com` | Target environment |
| `BROWSER` | `chromium` | `chromium`, `firefox`, or `webkit` |
| `HEADLESS` | `true` | Headless browser execution |
| `SLOW_MO` | `0` | Playwright action delay in milliseconds |
| `TIMEOUT_MS` | `15000` | Default locator timeout |

## Framework Features

- Page objects centralize locators and reusable actions.
- Registration tests generate unique email addresses for repeatable execution.
- Each test receives an isolated browser context.
- Failed tests automatically capture full-page screenshots.
- Execution logs are written to `reports/execution.log`.
- HTML results are written to `reports/report.html`.
- PyTest markers separate smoke, regression, and checkout coverage.
- GitHub Actions runs smoke tests in parallel and uploads reports and screenshots.

## Automation Impact

- Automated test cases created: **100**
- Latest full-suite execution time: **approximately 2 minutes 43 seconds** with
  four parallel workers
- Estimated manual execution time: **approximately 2.5 hours**, assuming an
  average of 1.5 minutes per test case across quick validations and full flows
- Estimated execution time reduction: **approximately 98%**
- Estimated repetitive human execution effort reduction: **approximately 98%**

These percentages compare one unattended automated run with one manual
execution of the same scenarios. They do not include framework development,
test maintenance, defect investigation, or exploratory testing effort.

## Notes

The target is a shared public demo environment. Its data and availability can
change without notice, so retries should be used sparingly and assertions should
continue to verify real business outcomes. Wishlist tests report a clear skip
when the public deployment exposes the wishlist page but disables product
wishlist actions.
