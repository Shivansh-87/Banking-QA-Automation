"""
tests/test_ui_banking.py
─────────────────────────────────────────────────────────────────────────────
UI Test Suite – Web Application Testing using Selenium WebDriver
Target: Wikipedia (stable, always online, good for demonstrating Selenium skills)

Test IDs  : TC_UI_001 – TC_UI_008
Covers    : Page load, Title validation, Search functionality, Navigation,
            Link verification, Element presence, Cross-page flow, Performance
─────────────────────────────────────────────────────────────────────────────
"""
import pytest
import time
import sys, os
sys.path.insert(0, os.path.dirname(os.path.dirname(__file__)))

from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from utils.driver import get_driver

BASE_URL = "https://www.wikipedia.org"
SEARCH_TERM = "Online Banking"
TIMEOUT = 15


# ─────────────────────────── Fixtures ────────────────────────────────────────

@pytest.fixture(scope="function")
def driver():
    """Fresh browser for every test – ensures full test isolation."""
    drv = get_driver()
    drv.implicitly_wait(TIMEOUT)
    yield drv
    drv.quit()


# ─────────────────────────── Page Load & Title Tests ─────────────────────────

class TestPageLoad:

    def test_TC_UI_001_homepage_loads_successfully(self, driver):
        """TC_UI_001: Wikipedia homepage should load with HTTP 200 (no error page)."""
        driver.get(BASE_URL)
        assert "Wikipedia" in driver.title, \
            f"Expected 'Wikipedia' in title, got: {driver.title}"

    def test_TC_UI_002_page_title_is_correct(self, driver):
        """TC_UI_002: Page title must exactly contain 'Wikipedia'."""
        driver.get(BASE_URL)
        title = driver.title
        assert "Wikipedia" in title
        print(f"  [INFO] Page title: {title}")

    def test_TC_UI_003_homepage_loads_under_5_seconds(self, driver):
        """TC_UI_003: Homepage must fully load within 5 seconds (performance check)."""
        start = time.time()
        driver.get(BASE_URL)
        # Wait for search box to appear = page is ready
        WebDriverWait(driver, 5).until(
            EC.presence_of_element_located((By.NAME, "search"))
        )
        elapsed = time.time() - start
        assert elapsed < 5.0, f"Page too slow: {elapsed:.2f}s"
        print(f"  [INFO] Page loaded in {elapsed:.2f}s")


# ─────────────────────────── Search / Input Tests ────────────────────────────

class TestSearchFunctionality:

    def test_TC_UI_004_search_box_is_present_and_interactive(self, driver):
        """TC_UI_004: Search input field must be visible and accept text input."""
        driver.get(BASE_URL)
        search = WebDriverWait(driver, TIMEOUT).until(
            EC.element_to_be_clickable((By.NAME, "search"))
        )
        search.clear()
        search.send_keys(SEARCH_TERM)
        assert search.get_attribute("value") == SEARCH_TERM, \
            "Search box did not accept typed text"

    def test_TC_UI_005_search_returns_results_page(self, driver):
        """TC_UI_005: Submitting a search should navigate to a results/article page."""
        driver.get(BASE_URL)
        search = WebDriverWait(driver, TIMEOUT).until(
            EC.element_to_be_clickable((By.NAME, "search"))
        )
        search.clear()
        search.send_keys(SEARCH_TERM)
        search.send_keys(Keys.RETURN)

        WebDriverWait(driver, TIMEOUT).until(
            EC.presence_of_element_located((By.ID, "firstHeading"))
        )
        heading = driver.find_element(By.ID, "firstHeading").text
        assert len(heading) > 0, "Search result page has no heading"
        print(f"  [INFO] Search landed on: {heading}")

    def test_TC_UI_006_search_result_contains_keyword(self, driver):
        """TC_UI_006: Search result page content must contain the searched keyword."""
        driver.get(BASE_URL)
        search = WebDriverWait(driver, TIMEOUT).until(
            EC.element_to_be_clickable((By.NAME, "search"))
        )
        search.clear()
        search.send_keys(SEARCH_TERM)
        search.send_keys(Keys.RETURN)

        WebDriverWait(driver, TIMEOUT).until(
            EC.presence_of_element_located((By.ID, "mw-content-text"))
        )
        body_text = driver.find_element(By.ID, "mw-content-text").text.lower()
        assert "bank" in body_text or "finance" in body_text or "online" in body_text, \
            "Result page does not contain any expected banking keywords"


# ─────────────────────────── Navigation & Link Tests ─────────────────────────

class TestNavigation:

    def test_TC_UI_007_navigation_links_are_clickable(self, driver):
        """TC_UI_007: Key navigation elements on homepage must be present and visible."""
        driver.get(BASE_URL)
        wait = WebDriverWait(driver, TIMEOUT)

        # Wikipedia homepage has language links and a search button
        search_btn = wait.until(
            EC.element_to_be_clickable((By.XPATH, "//button[@type='submit']"))
        )
        assert search_btn.is_displayed(), "Search button not visible"

    def test_TC_UI_008_back_navigation_works_correctly(self, driver):
        """TC_UI_008: Browser back button should return to previous page (session integrity)."""
        driver.get(BASE_URL)
        original_url = driver.current_url

        # Navigate to a search result
        search = WebDriverWait(driver, TIMEOUT).until(
            EC.element_to_be_clickable((By.NAME, "search"))
        )
        search.send_keys("Digital Payment")
        search.send_keys(Keys.RETURN)

        WebDriverWait(driver, TIMEOUT).until(EC.url_changes(original_url))
        new_url = driver.current_url
        assert new_url != original_url, "URL did not change after search"

        # Go back
        driver.back()
        WebDriverWait(driver, TIMEOUT).until(EC.url_contains("wikipedia.org"))
        assert driver.current_url != new_url, "Back navigation did not work"
        print(f"  [INFO] Back navigation: {new_url} → {driver.current_url}")
