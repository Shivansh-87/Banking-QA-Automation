"""
pages/dashboard_page.py
Page Object Model for the Guru99 Bank manager dashboard.
"""
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
import config


class DashboardPage:
    # ── Locators ────────────────────────────────────────────────────────────
    WELCOME_TEXT   = (By.XPATH, "//marquee")
    NEW_CUSTOMER   = (By.LINK_TEXT, "New Customer")
    NEW_ACCOUNT    = (By.LINK_TEXT, "New Account")
    DEPOSIT        = (By.LINK_TEXT, "Deposit")
    WITHDRAWAL     = (By.LINK_TEXT, "Withdrawal")
    FUND_TRANSFER  = (By.LINK_TEXT, "Fund Transfer")
    BALANCE_ENQUIRY= (By.LINK_TEXT, "Balance Enquiry")
    LOGOUT         = (By.LINK_TEXT, "Log out")
    MANAGER_ID     = (By.XPATH, "//td[contains(text(),'Manger Id')]")

    def __init__(self, driver):
        self.driver = driver
        self.wait   = WebDriverWait(driver, config.TIMEOUT)

    def is_loaded(self):
        try:
            self.wait.until(EC.url_contains("Managerhomepage"))
            return True
        except Exception:
            return False

    def get_welcome_text(self):
        try:
            el = self.wait.until(EC.presence_of_element_located(self.WELCOME_TEXT))
            return el.text
        except Exception:
            return ""

    def get_manager_id(self):
        try:
            el = self.wait.until(EC.presence_of_element_located(self.MANAGER_ID))
            return el.text
        except Exception:
            return ""

    def navigate_to(self, link_text):
        el = self.wait.until(EC.element_to_be_clickable((By.LINK_TEXT, link_text)))
        el.click()

    def logout(self):
        self.driver.find_element(*self.LOGOUT).click()
        try:
            self.driver.switch_to.alert.accept()
        except Exception:
            pass
