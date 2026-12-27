
from playwright.sync_api import Page, expect


class InventoryPage:

    def __init__(self, page: Page):
        self.page = page
        self.page_title = page.locator(".title")
        self.sort_dropdown = page.locator(".product_sort_container")
        self.product_prices = page.locator(".inventory_item_price")
        self.cart_badge = page.locator(".shopping_cart_badge")

    def verify_products_page(self):
        expect(self.page_title).to_have_text("Products")

    def sort_price_low_to_high(self):
        self.sort_dropdown.select_option("lohi")

    def add_backpack_to_cart(self):
        self.page.locator(
            "#add-to-cart-sauce-labs-backpack"
        ).click()
        expect(self.cart_badge).to_have_text("1")

    def open_cart(self):
        self.page.locator(".shopping_cart_link").click()
