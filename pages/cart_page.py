
from playwright.sync_api import Page, expect


class CartPage:

    def __init__(self, page: Page):
        self.page = page
        self.product_name = page.locator(".inventory_item_name")
        self.checkout_button = page.locator("#checkout")

    def verify_backpack_in_cart(self):
        expect(
            self.product_name.filter(
                has_text="Sauce Labs Backpack"
            )
        ).to_have_count(1)

    def proceed_to_checkout(self):
        self.checkout_button.click()
