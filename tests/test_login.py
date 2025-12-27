import pytest
from pages.login_page import LoginPage
from utils.read_data import get_login_data

@pytest.mark.parametrize("data", get_login_data())
def test_valid_login(driver, data):
    login_page = LoginPage(driver)
    login_page.login(data["username"], data["password"])
    assert login_page.is_dashboard_displayed()
