from time import sleep

from selenium.webdriver.common.by import By


class checkout:
    def __init__(self,driver):
        self.driver = driver
        self.first_name_id = "first-name"
        self.last_name_id = "last-name"
        self.postal_code_id = "postal-code"
        self.continue_id = "continue"
        self.finish_id = "finish"
        self.confirmation = "//h2[text()]"
    def fill_checkout(self,first_name,last_name,postal_code):
        self.driver.find_element(By.ID,self.first_name_id).send_keys(first_name)
        sleep(5)
        self.driver.find_element(By.ID, self.last_name_id).send_keys(last_name)
        self.driver.find_element(By.ID,self.postal_code_id).send_keys(postal_code)

    def complete_order(self):
        self.driver.find_element(By.ID, self.continue_id).click()
        self.driver.find_element(By.ID, self.finish_id).click()

    def get_confirmation(self):

        self.driver.find_element(By.XPATH,self.confirmation).text()