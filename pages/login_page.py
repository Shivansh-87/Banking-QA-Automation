"""
pages/login_page.py
Page Object Model for the Guru99 Bank login page.
Encapsulates all locators and actions so tests stay clean.
"""
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
import config


class LoginPage:
    # ── Locators ────────────────────────────────────────────────────────────
    URL             = config.BASE_URL_UI + "/index.php"
    USER_INPUT      = (By.NAME, "uid")
    PASS_INPUT      = (By.NAME, "password")
    LOGIN_BTN       = (By.NAME, "btnLogin")
    ERROR_MSG       = (By.CLASS_NAME, "errmsg")
    WELCOME_HEADING = (By.XPATH, "//marquee[contains(text(),'Welcome')]")

    def __init__(self, driver):
        self.driver = driver
        self.wait   = WebDriverWait(driver, config.TIMEOUT)

    def open(self):
        self.driver.get(self.URL)
        return self

    def enter_username(self, username):
        field = self.wait.until(EC.presence_of_element_located(self.USER_INPUT))
        field.clear()
        field.send_keys(username)
        return self

    def enter_password(self, password):
        field = self.driver.find_element(*self.PASS_INPUT)
        field.clear()
        field.send_keys(password)
        return self

    def click_login(self):
        self.driver.find_element(*self.LOGIN_BTN).click()
        return self

    def login(self, username, password):
        return self.open().enter_username(username).enter_password(password).click_login()

    def get_error_message(self):
        try:
            return self.wait.until(EC.visibility_of_element_located(self.ERROR_MSG)).text
        except Exception:
            return ""

    def is_login_successful(self):
        try:
            self.wait.until(EC.url_contains("Managerhomepage"))
            return True
        except Exception:
            return False
