from playwright.sync_api import sync_playwright, expect

with sync_playwright() as p:
    browser = p.chromium.launch(headless=False)
    page = browser.new_page()
    page.goto("https://nikita-filonov.github.io/qa-automation-engineer-ui-course/#/auth/registration")

    email_input_reg = page.get_by_test_id("registration-form-email-input").locator("input")
    email_input_reg.fill("user.name@gmail.com")

    user_input_reg = page.get_by_test_id("registration-form-username-input").locator("input")
    user_input_reg.fill("username")

    pwd_input_reg = page.get_by_test_id("registration-form-password-input").locator("input")
    pwd_input_reg.fill("password")

    btn_reg = page.get_by_test_id("registration-page-registration-button")
    btn_reg.click()

    expect(page.get_by_test_id("dashboard-toolbar-title-text")).to_be_visible()