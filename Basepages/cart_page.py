from selenium.webdriver.common.by import By


class cart_page:
    def __init__(self,driver):
        self.driver = driver
        self.checkout_id = "checkout"

    def checkout(self):
        self.driver.find_element(By.ID,self.checkout_id).click()

    def remove_from_cart(self,product_id):
        self.driver.find_element(By.ID,f"remove{product_id}").click()
