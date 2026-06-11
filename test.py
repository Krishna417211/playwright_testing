import os
from dotenv import load_dotenv
from playwright.sync_api import sync_playwright, expect

load_dotenv()

USERNAME = os.getenv("SAUCE_USERNAME", "standard_user")
PASSWORD = os.getenv("SAUCE_PASSWORD", "secret_sauce")
BASE_URL = "https://www.saucedemo.com"

page = None

try:
    with sync_playwright() as p:
        browser = p.chromium.launch(headless=False, slow_mo=800)
        page = browser.new_page()

        page.goto(f"{BASE_URL}/")
        page.get_by_placeholder("Username").fill(USERNAME)
        page.get_by_placeholder("Password").fill(PASSWORD)
        page.get_by_role("button", name="Login").click()
        expect(page).to_have_url(f"{BASE_URL}/inventory.html")


        page.locator(".inventory_item").filter(has_text="Sauce Labs Backpack").get_by_role("button", name="Add to cart").click()
        page.locator(".inventory_item").filter(has_text="Sauce Labs Bike Light").get_by_role("button", name="Add to cart").click()
        expect(page.locator(".shopping_cart_badge")).to_have_text("2")

        page.locator(".shopping_cart_link").click()
        expect(page).to_have_url(f"{BASE_URL}/cart.html")


        page.locator(".cart_item").filter(has_text="Sauce Labs Backpack").get_by_role("button", name="Remove").click()
        expect(page.locator(".cart_item")).to_have_count(1)
        print(page.url)

        page.get_by_role("button", name="Continue Shopping").click()
        expect(page).to_have_url(f"{BASE_URL}/inventory.html")


        page.locator(".product_sort_container").select_option(label="Name (Z to A)")
        page.get_by_role("button", name="Open Menu").click()
        page.locator("#about_sidebar_link").click()
        expect(page).to_have_url("https://saucelabs.com/")

        page.go_back()
        browser.close()

except Exception as e:
    print("ERROR:", e)

finally:
    if page and not page.is_closed():
        page.pause()