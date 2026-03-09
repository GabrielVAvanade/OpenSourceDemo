from playwright.sync_api import Page, expect


class LoginPage:
    def __init__(self, page: Page):
        self.page = page
        self.username_input = page.locator('input[name="username"]')
        self.password_input = page.locator('input[name="password"]')
        self.login_button = page.get_by_role("button", name="Login")
        self.invalid_credentials_message = page.locator("p.oxd-alert-content-text")

    def goto(self, base_url: str) -> None:
        self.page.goto(base_url)
        expect(self.username_input).to_be_visible()
        expect(self.password_input).to_be_visible()
        expect(self.login_button).to_be_visible()

    def login(self, username: str, password: str) -> None:
        self.username_input.fill(username)
        self.password_input.fill(password)
        self.login_button.click()

    def validate_invalid_credentials_message(self) -> None:
        expect(self.invalid_credentials_message).to_be_visible()
        expect(self.invalid_credentials_message).to_have_text("Invalid credentials")