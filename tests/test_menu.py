from playwright.sync_api import expect

from pages.login_page import LoginPage
from pages.menu_page import MenuPage


def test_reset_app_state_and_logout(page):
    login_page = LoginPage(page)
    login_page.login("standard_user", "secret_sauce")

    page.locator('[data-test="add-to-cart-sauce-labs-backpack"]').click()
    cart_badge = page.locator('[data-test="shopping-cart-badge"]')
    expect(cart_badge).to_have_text("1")

    menu_page = MenuPage(page)
    menu_page.open_menu()
    menu_page.reset_app_state()
    menu_page.close_menu()

    expect(cart_badge).not_to_be_visible()
    expect(page.get_by_role("button", name="Add to cart").first).to_be_visible()

    menu_page.open_menu()
    menu_page.logout()
