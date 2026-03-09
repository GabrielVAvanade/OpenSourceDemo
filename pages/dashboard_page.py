import re
from playwright.sync_api import Page, expect


class DashboardPage:
    def __init__(self, page: Page):
        self.page = page
        self.dashboard_title = page.locator("h6")

    def validate_loaded(self) -> None:
        self.page.wait_for_url("**/dashboard/index")
        expect(self.page).to_have_url(re.compile(r".*/dashboard/index$"))
        expect(self.dashboard_title).to_contain_text("Dashboard")