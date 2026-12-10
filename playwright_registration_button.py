from playwright.sync_api import sync_playwright, expect

with sync_playwright() as playwright:
    browser = playwright.chromium.launch(headless=False)
    page = browser.new_page()

    # 1. Открыть страницу регистрации
    page.goto("https://nikita-filonov.github.io/qa-automation-engineer-ui-course/#/auth/registration")

    # Локаторы элементов страницы
    email_input = page.get_by_test_id("registration-form-email-input").locator("input")
    username_input = page.get_by_test_id("registration-form-username-input").locator("input")
    password_input = page.get_by_test_id("registration-form-password-input").locator("input")
    registration_button = page.get_by_test_id("registration-page-registration-button")

    # 2. Проверить, что кнопка "Registration" находится в состоянии disabled
    expect(registration_button).to_be_disabled()

    # 3. Заполнить поле Email
    email_input.fill("user.name@gmail.com")

    # 4. Заполнить поле Username
    username_input.fill("username")

    # 5. Заполнить поле Password
    password_input.fill("password")

    # 6. Проверить, что кнопка "Registration" перешла в состояние enabled
    expect(registration_button).to_be_enabled()
