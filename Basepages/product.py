from selenium.webdriver.common.by import By

class Product:
    def __init__(self,driver):
        self.driver = driver
        self.cart_a="shopping_cart_link"

    def add_product_to_cart(self,product_id):
        self.driver.find_element(By.ID,f"add-to-cart-{product_id}").clcik()

    def open_cart(self):
        self.driver.find_element(By.LINK_TEXT,self.cart_a).click()

