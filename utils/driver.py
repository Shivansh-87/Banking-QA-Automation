"""
utils/driver.py
Sets up a Chrome (or Firefox) WebDriver using webdriver-manager
so no manual driver download is needed.
"""
from selenium import webdriver
from selenium.webdriver.chrome.service import Service as ChromeService
from selenium.webdriver.firefox.service import Service as FirefoxService
from webdriver_manager.chrome import ChromeDriverManager
from webdriver_manager.firefox import GeckoDriverManager
from selenium.webdriver.chrome.options import Options as ChromeOptions
from selenium.webdriver.firefox.options import Options as FirefoxOptions
import config


def get_driver():
    browser = config.BROWSER.lower()

    if browser == "chrome":
        opts = ChromeOptions()
        if config.HEADLESS:
            opts.add_argument("--headless=new")
        opts.add_argument("--start-maximized")
        opts.add_argument("--disable-notifications")
        driver = webdriver.Chrome(
            service=ChromeService(ChromeDriverManager().install()),
            options=opts
        )
    elif browser == "firefox":
        opts = FirefoxOptions()
        if config.HEADLESS:
            opts.add_argument("--headless")
        driver = webdriver.Firefox(
            service=FirefoxService(GeckoDriverManager().install()),
            options=opts
        )
    else:
        raise ValueError(f"Unsupported browser: {browser}")

    driver.implicitly_wait(config.TIMEOUT)
    return driver
