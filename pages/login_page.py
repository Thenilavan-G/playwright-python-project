from playwright.sync_api import Page

class LoginPage:
    def __init__(self, page: Page):
        self.page = page

    def login(self, username: str, password: str):
        # Fill username & password and submit
        self.page.fill("input[id='username']", username)
        self.page.fill("input[id='password']", password)
        self.page.click("button[type='submit']")
        # Alternative: self.page.keyboard.press("Enter")