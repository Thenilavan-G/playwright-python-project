import sys
import os
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

from pages.login_page import LoginPage
from playwright.sync_api import sync_playwright

def test_login():
    with sync_playwright() as p:
        browser = p.chromium.launch(headless=False)
        page = browser.new_page()

        # Navigate to URL
        page.goto("https://www.qaplayground.com/bank")

        # Initialize Login Page
        login_page = LoginPage(page)

        # Perform login
        login_page.login("admin", "admin123")

        # Optional: print title or assert
        print(page.title())
        assert "Bank" in page.title()  # simple assertion

        browser.close()