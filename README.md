# Playwright Automation

A Python and Playwright automation project for testing the Sauce Demo web application.
The project follows the Page Object Model and uses pytest for test discovery and execution.

## Features

- Login and logout
- Product sorting
- Adding products to the cart
- Checkout and order placement
- Application menu and state reset
- Playwright iframe and frame-locator examples (isolated demo page)
- Playwright alert, confirm, and prompt dialog examples (isolated demo page)
- HTML test reports
- Screenshots and Playwright traces for test debugging
- Test execution logging

## Project Structure

```text
playwright_project/
|-- pages/                 # Page Object Model classes
|-- tests/                 # pytest test cases
|-- Utils/                 # Shared utilities such as logging
|-- logs/                  # Application execution logs
|-- reports/               # Generated HTML reports
|-- screenshots/           # Screenshots captured after failed tests
|-- traces/                # Playwright trace files
|-- conftest.py            # Shared pytest fixtures and hooks
|-- pytest.ini             # pytest configuration
`-- requirements.txt        # Python dependencies
```

## Prerequisites

- Python 3.10 or later
- pip
- Windows PowerShell or Command Prompt
- Internet access to open https://www.saucedemo.com/

## Setup

Create and activate a virtual environment:

```powershell
python -m venv .venv
.venv\Scripts\Activate.ps1
```

Install the dependencies:

```powershell
python -m pip install --upgrade pip
pip install -r requirements.txt
```

Install the Playwright browser:

```powershell
playwright install chromium
```

## Running Tests

Run the complete test suite:

```powershell
pytest
```

Run a specific test file:

```powershell
pytest tests/test_login.py
pytest tests/test_purchase.py
pytest tests/test_menu.py
```

Run a test in verbose mode:

```powershell
pytest tests/test_menu.py -v
pytest tests/test_frames.py -v
pytest tests/test_dialogs.py -v
```

The standard SauceDemo flows do not include iframes. The iframe tests use an
inline demo document to verify Playwright frame interactions without changing
or misrepresenting SauceDemo behavior.

The alert and dialog tests also use an inline demo document. They cover accepting
alerts, accepting or dismissing confirms, and supplying a value to a prompt.

## Test Reports

The pytest configuration generates a self-contained HTML report at:

```text
reports/report.html
```

When a test fails, the fixture in `conftest.py` captures:

- A full-page screenshot in `screenshots/`
- A Playwright trace in `traces/`

The trace can be reviewed with:

```powershell
playwright show-trace traces/<test-name>.zip
```

## Page Objects

The automation is separated into reusable page classes:

- `LoginPage` - authentication actions
- `InventoryPage` - inventory sorting and menu actions
- `ProductPage` - product selection actions
- `CartPage` - cart and checkout navigation
- `CheckoutPage` - customer information and order completion
- `MenuPage` - menu, app-state reset, and logout actions

## Test Data

The project uses the public Sauce Demo credentials:

```text
Username: standard_user
Password: secret_sauce
```
