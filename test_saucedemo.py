import re
from playwright.sync_api import Page, expect

BASE_URL = "https://www.saucedemo.com"
USERNAME = "standard_user"
PASSWORD = "secret_sauce"

def login(page: Page):
    page.goto(BASE_URL)
    page.locator("#user-name").fill(USERNAME)
    page.locator("#password").fill(PASSWORD)
    page.locator("#login-button").click()
    expect(page).to_have_url(re.compile(r".*inventory.html"))

def test_successful_login(page: Page):
    login(page)
    expect(page.locator(".title")).to_have_text("Products")

def test_sort_price_low_to_high(page: Page):
    login(page)
    page.locator(".product_sort_container").select_option("lohi")
    prices = page.locator(".inventory_item_price").all_text_contents()
    values = [float(p.replace("$", "")) for p in prices]
    assert values == sorted(values), f"Prices are not ascending: {values}"

def test_add_backpack_to_cart(page: Page):
    login(page)
    page.locator("#add-to-cart-sauce-labs-backpack").click()
    expect(page.locator(".shopping_cart_badge")).to_have_text("1")
    page.locator(".shopping_cart_link").click()
    expect(page.locator(".inventory_item_name").filter(has_text="Sauce Labs Backpack")).to_have_count(1)
def test_checkout_required_first_name_validation(page: Page):
    login(page)
    page.locator("#add-to-cart-sauce-labs-backpack").click()
    page.locator(".shopping_cart_link").click()
    page.locator("#checkout").click()
    page.locator("#continue").click()
    expect(page.locator("[data-test='error']")).to_contain_text("First Name is required")
