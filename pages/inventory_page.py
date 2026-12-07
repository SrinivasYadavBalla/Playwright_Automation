class InventoryPage:

    sort_options = {"A to Z": "az","Z to A": "za","Low to High": "lohi","High to Low": "hilo"}

    def __init__(self, page):
        self.page = page
        self.open_menu = page.get_by_role("button",name='Open Menu')
        self.logout_button = page.get_by_text("Logout", exact=True)

    def sort_products(self, sort_type):
        option = self.sort_options[sort_type]
        self.page.locator("[data-test='product-sort-container']").select_option(option)

    def click_menu(self):
        self.open_menu.click()

    def Logout(self):
        self.logout_button.wait_for(state="visible")
        self.logout_button.click()
