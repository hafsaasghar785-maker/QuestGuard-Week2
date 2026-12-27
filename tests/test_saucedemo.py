from pages.login_page import LoginPage
from pages.inventory_page import InventoryPage
from pages.cart_page import CartPage
from pages.checkout_page import CheckoutPage
from playwright.sync_api import expect

def test_successful_login(page):
    login = LoginPage(page)
    login.open()
    login.login()

    inventory = InventoryPage(page)
    inventory.verify_products_page()


def test_sort_price_low_to_high(page):
    login = LoginPage(page)
    login.open()
    login.login()

    inventory = InventoryPage(page)
    inventory.sort_price_low_to_high()

    prices = inventory.product_prices.all_text_contents()
    values = [float(price.replace("$", "")) for price in prices]

    assert values == sorted(values), f"Prices are not ascending: {values}"


def test_add_backpack_to_cart(page):
    login = LoginPage(page)
    login.open()
    login.login()

    inventory = InventoryPage(page)
    inventory.add_backpack_to_cart()
    inventory.open_cart()

    cart = CartPage(page)
    cart.verify_backpack_in_cart()


def test_checkout_required_first_name_validation(page):
    login = LoginPage(page)
    login.open()
    login.login()

    inventory = InventoryPage(page)
    inventory.add_backpack_to_cart()
    inventory.open_cart()

    cart = CartPage(page)
    cart.proceed_to_checkout()

    checkout = CheckoutPage(page)
    checkout.continue_without_details()
    checkout.verify_first_name_error()


def test_invalid_login(page):
    login = LoginPage(page)
    login.open()

    login.username_input.fill("wrong_user")
    login.password_input.fill("wrong_password")
    login.login_button.click()

    error_message = page.locator("[data-test='error']")
    expect(error_message).to_contain_text(
        "Username and password do not match"
    )
def test_empty_username_validation(page):
    login = LoginPage(page)
    login.open()

    login.username_input.fill("")
    login.password_input.fill("secret_sauce")
    login.login_button.click()

    error_message = page.locator("[data-test='error']")
    expect(error_message).to_contain_text(
        "Username is required"
    )