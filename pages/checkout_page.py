
from playwright.sync_api import Page, expect


class CheckoutPage:

    def __init__(self, page: Page):
        self.page = page
        self.continue_button = page.locator("#continue")
        self.error_message = page.locator("[data-test='error']")

    def continue_without_details(self):
        self.continue_button.click()

    def verify_first_name_error(self):
        expect(self.error_message).to_contain_text(
            "First Name is required"
        )
