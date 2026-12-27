
import re
from playwright.sync_api import Page, expect


class LoginPage:

    BASE_URL = "https://www.saucedemo.com"
    USERNAME = "standard_user"
    PASSWORD = "secret_sauce"

    def __init__(self, page: Page):
        self.page = page
        self.username_input = page.locator("#user-name")
        self.password_input = page.locator("#password")
        self.login_button = page.locator("#login-button")

    def open(self):
        self.page.goto(self.BASE_URL)

    def login(self, username=None, password=None):
        self.username_input.fill(username or self.USERNAME)
        self.password_input.fill(password or self.PASSWORD)
        self.login_button.click()
        expect(self.page).to_have_url(
            re.compile(r".*inventory.html")
        )
