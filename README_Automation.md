# QuestGuard – SauceDemo Automation Project

A web application automation testing project using **Playwright, Python, and Pytest** on the SauceDemo website.

## Project Overview

This project automates important user workflows and validation scenarios on https://www.saucedemo.com.

The project follows the **Page Object Model (POM)** design pattern to keep page locators, actions, and test cases organized and reusable.

## Technology Stack

- Python 3.14.7
- Playwright
- Pytest
- Pytest-HTML
- Chromium
- Visual Studio Code

## Project Structure

```text
QuestGuard_Automation_Starter/
│
├── pages/
│   ├── __init__.py
│   ├── login_page.py
│   ├── inventory_page.py
│   ├── cart_page.py
│   └── checkout_page.py
│
├── tests/
│   └── test_saucedemo.py
│
├── pytest.ini
├── requirements.txt
├── README_Automation.md
└── report.html
```

## Automated Test Cases

The project currently includes 6 automated tests:

1. Successful Login – verifies login using valid credentials.
2. Price Sorting – verifies products are sorted from low to high.
3. Add Backpack to Cart – verifies the backpack is added successfully.
4. Checkout Validation – checks the required First Name field.
5. Invalid Login – verifies the error message for incorrect credentials.
6. Empty Username Validation – verifies the required username error.

## Installation and Setup

1. Install Python 3.10 or later.
2. Open the project folder in VS Code.
3. Create and activate a virtual environment:

```bash
python -m venv .venv
.venv\Scripts\activate
```

4. Install dependencies:

```bash
python -m pip install -r requirements.txt
```

5. Install Chromium:

```bash
python -m playwright install chromium
```

## Run Automated Tests

Run the complete test suite:

```bash
python -m pytest -v
```

## Generate HTML Test Report

```bash
python -m pytest --html=report.html --self-contained-html
```

Open `report.html` in a browser to view the test results.

## Test Execution Results

The test suite was executed three consecutive times.

| Run | Passed | Failed |
|---|---:|---:|
| Run 1 | 6 | 0 |
| Run 2 | 6 | 0 |
| Run 3 | 6 | 0 |

**Final HTML Report:**
- Total tests: 6
- Passed: 6
- Failed: 0
- Skipped: 0

A pytest warning was observed during execution; all six tests passed successfully.

## Key Learning Outcomes

- UI automation using Playwright.
- Writing and executing test cases with Pytest.
- Page Object Model implementation.
- Positive and negative testing.
- Form validation testing.
- Generating HTML test reports.
- Repeated test execution and result verification.

## Demo

A 30–60 second demo can show the test execution in the VS Code terminal, followed by the final test results and HTML report.