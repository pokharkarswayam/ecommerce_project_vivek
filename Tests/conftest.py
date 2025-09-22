import yaml
from selenium import webdriver
import pytest
from selenium.webdriver.chrome.service import  Service
from webdriver_manager.chrome import ChromeDriverManager

@pytest.fixture(scope="function")
def driver():
    ser = Service(ChromeDriverManager().install())
    driver = webdriver.Chrome(service=ser)
    driver.maximize_window()
    yield driver
    driver.quit()


@pytest.fixture(scope="session")
def login_date():
    """Load login test data from YAML"""
    with open("test_data.yml") as f:
        data = yaml.safe_load(f)
    return data["login_data"]  # returns list of dicts

