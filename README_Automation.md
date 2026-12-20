# QuestGuard – SauceDemo Automation Starter

Playwright + Pytest starter suite for https://www.saucedemo.com.

## Automated checks
- Successful login with standard_user
- Price sorting (low to high)
- Add Backpack to cart and verify cart contents
- Checkout First Name required-field validation

## Windows setup
1. Install Python 3.10 or later.
2. Open this folder in VS Code and open Terminal > New Terminal.
3. Run:

```bash
python -m venv .venv
.venv\\Scripts\\activate
pip install -r requirements.txt
python -m playwright install chromium
```

## Run tests

```bash
pytest
```

This suite has not been run on your computer yet. Use the actual terminal results as evidence.

## 30–60 second demo
Record the VS Code terminal showing the `pytest` command, tests executing, and the real final PASSED/FAILED summary. Do not alter test results.
