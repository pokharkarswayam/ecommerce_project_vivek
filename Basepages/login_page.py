from Utils.config import Base_url
from selenium.webdriver.common.by import By
from selenium.webdriver.chrome.options import Options

class login_page:

    def __init__(self,driver):
        self.driver = driver
        self.username_input_id = "user-name"
        self.password_input_id = "password"
        self.login_button_id = "login-button"
        self.error_message = "h3[data-test='error']"

    def open(self):
        self.driver.get(Base_url)

    def login(self,username,password):
        self.driver.find_element(By.ID,self.username_input_id).send_keys(username)
        self.driver.find_element(By.ID,self.password_input_id).send_keys(password)
        self.driver.find_element(By.ID,self.login_button_id).click()

    def get_error_message(self):
        return self.driver.find_element("css selector", self.error_message).text


