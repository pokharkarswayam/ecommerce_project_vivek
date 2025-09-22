from Basepages.checkout import checkout
from Basepages.login_page import login_page
from Utils.config import username,password
from Utils.TestData import CHECKOUT_DATA
from Basepages.product import Product
from Utils.TestData import CHECKOUT_DATA
from Basepages.cart_page import cart_page
from Utils.db_utils import db,fetch_orders

def test_checkout_db_validation(driver):
    loginpage=login_page(driver)
    loginpage.open()
    loginpage.login(username,password)

    objproduct = Product(driver)
    objproduct.add_product_to_cart(CHECKOUT_DATA["product"])
    objproduct.open_cart()

    objcart = cart_page(driver)
    objcart.checkout()

    obj_checkout = checkout(driver)
    obj_checkout.fill_checkout(CHECKOUT_DATA["first_name"],CHECKOUT_DATA["last_name"],CHECKOUT_DATA["zip_code"])
    obj_checkout.complete_order()

    message = obj_checkout.get_confirmation()
    assert "Thank you for your order!" in message

    orders = fetch_orders(username)
    assert any(CHECKOUT_DATA["product"] in str(row) for row in orders)