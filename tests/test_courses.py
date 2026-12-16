import pytest
from playwright.sync_api import sync_playwright, expect

@pytest.mark.courses
@pytest.mark.regression
def test_empty_courses_list():
    with sync_playwright() as playwright:
        browser = playwright.chromium.launch(headless=False)
        context = browser.new_context()
        page = context.new_page()

        page.goto("https://nikita-filonov.github.io/qa-automation-engineer-ui-course/#/auth/registration")

        email_input = page.get_by_test_id("registration-form-email-input").locator("input")
        username_input = page.get_by_test_id("registration-form-username-input").locator("input")
        password_input = page.get_by_test_id("registration-form-password-input").locator("input")
        registration_button = page.get_by_test_id("registration-page-registration-button")

        expect(registration_button).to_be_disabled()

        email_input.fill("user.name@gmail.com")
        username_input.fill("username")
        password_input.fill("password")
        registration_button.click()

        context.storage_state(path="auth_state.json")
        browser.close()

        # Новая сессия браузера
        browser = playwright.chromium.launch(headless=False)
        context_new = browser.new_context(storage_state="auth_state.json")
        page_new = context_new.new_page()

        page_new.goto("https://nikita-filonov.github.io/qa-automation-engineer-ui-course/#/courses")

        # Проверка заголовка "Courses"
        courses_title = page_new.get_by_test_id("courses-list-toolbar-title-text")
        expect(courses_title).to_be_visible()
        expect(courses_title).to_have_text("Courses")

        # Проверка заголовка пустого блока "There is no results"
        empty_view_title = page_new.get_by_test_id("courses-list-empty-view-title-text")
        expect(empty_view_title).to_be_visible()
        expect(empty_view_title).to_have_text("There is no results")

        # Проверка иконки пустого блока
        empty_view_icon = page_new.get_by_test_id("courses-list-empty-view-icon")
        expect(empty_view_icon).to_be_visible()

        # Проверка описания пустого блока
        empty_view_description = page_new.get_by_test_id("courses-list-empty-view-description-text")
        expect(empty_view_description).to_be_visible()
        expect(empty_view_description).to_have_text("Results from the load test pipeline will be displayed here")

        browser.close()