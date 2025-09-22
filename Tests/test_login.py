import pytest
import yaml
import os
from Basepages.login_page import login_page

file_path = os.path.join(os.path.dirname(__file__), "../Utils/test_data.yml")

with open(file_path, "r") as f:
    LOGIN_DATA = yaml.safe_load(f)["login_data"]


@pytest.mark.parametrize("data",LOGIN_DATA)
def test_login(driver,data):
    loginpage= login_page(driver)
    loginpage.open()
    loginpage.login(data["username"],data["password"])

    if data["expected"]=="success":
        assert "inventory.html" in driver.current_url
    else:
        error = loginpage.get_error_message()
        assert "do not match any user" in error