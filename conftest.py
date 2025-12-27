import pytest
from selenium import webdriver
from utils.config import URL

@pytest.fixture
def driver():
    driver = webdriver.Chrome()
    driver.maximize_window()
    driver.get(URL)
    yield driver
    driver.quit()

def pytest_html_report_title(report):
    report.title = "OrangeHRM Automation Test Report"
