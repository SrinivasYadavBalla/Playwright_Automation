from pages.login_page import LoginPage
from pages.product_page import ProductPage
from pages.cart_page import CartPage
from pages.checkout_page import CheckoutPage
from pages.inventory_page import InventoryPage
import time

def test_complete_purchase(page):

    login_page = LoginPage(page)
    login_page.login("standard_user", "secret_sauce")

    inventory = InventoryPage(page)
    inventory.sort_products("Low to High")
    time.sleep(5)
    product_page = ProductPage(page)
    product_page.add_product_to_cart("Sauce Labs Backpack")

    cart_page = CartPage(page)
    cart_page.open_cart()
    cart_page.click_checkout()

    checkout_page = CheckoutPage(page)
    checkout_page.enter_customer_details("Srinivas","Yadav","500001")
    checkout_page.click_continue()
    checkout_page.place_order()
    time.sleep(10)
    assert checkout_page.success_message.is_visible()

    inventory.click_menu()
    time.sleep(5)
    inventory.Logout()