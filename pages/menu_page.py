from playwright.sync_api import expect

from Utils.logger import get_logger


class MenuPage:

    def __init__(self, page):
        self.page = page
        self.logger = get_logger("MenuPage")

        self.open_menu_button = page.get_by_role("button", name="Open Menu")
        self.close_menu_button = page.get_by_role("button", name="Close Menu")
        self.reset_app_state_button = page.get_by_text("Reset App State", exact=True)
        self.logout_button = page.get_by_text("Logout", exact=True)

    def open_menu(self):
        self.logger.info("Opening side menu")
        self.open_menu_button.click()
        expect(self.reset_app_state_button).to_be_visible()

    def reset_app_state(self):
        self.logger.info("Resetting app state")
        self.reset_app_state_button.click()
        expect(self.reset_app_state_button).to_be_visible()

    def close_menu(self):
        self.logger.info("Closing side menu")
        self.close_menu_button.click()
        expect(self.close_menu_button).not_to_be_visible()

    def logout(self):
        self.logger.info("Logging out")
        self.logout_button.click()
        expect(self.page).to_have_url("https://www.saucedemo.com/")
