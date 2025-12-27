from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

class LoginPage:

    def __init__(self, driver):
        self.driver = driver
        self.wait = WebDriverWait(driver, 15)

    username_input = (By.NAME, "username")
    password_input = (By.NAME, "password")
    login_button = (By.XPATH, "//button[@type='submit']")

    # Dashboard unique element
    dashboard_header = (By.XPATH, "//h6[text()='Dashboard']")

    def login(self, username, password):
        self.wait.until(EC.visibility_of_element_located(self.username_input)) \
            .send_keys(username)
        self.wait.until(EC.visibility_of_element_located(self.password_input)) \
            .send_keys(password)
        self.wait.until(EC.element_to_be_clickable(self.login_button)).click()

    def is_dashboard_displayed(self):
        return self.wait.until(
            EC.visibility_of_element_located(self.dashboard_header)
        ).is_displayed()
