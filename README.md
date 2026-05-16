# 🏦 Banking QA Automation Suite

A professional **Test Automation Framework** for a digital banking web application and REST API, built using **Python · Selenium · Pytest · Page Object Model**.

This project simulates the kind of QA automation work done in real banking environments — covering UI flows, API validation, schema testing, performance checks, and session security.

---

## 🎯 What This Tests

| Layer | Target | Tools |
|-------|--------|-------|
| **UI / E2E** | Guru99 Demo Bank (login, dashboard, fund transfer, logout) | Selenium · POM |
| **REST API** | Reqres.in mock banking API (auth, accounts, transactions) | Requests · Pytest |
| **CI Pipeline** | Auto-runs API tests on every GitHub push | GitHub Actions |

---

## 🗂️ Project Structure

```
banking_qa/
├── config.py                  # Central configuration (URLs, credentials, browser)
├── conftest.py                # Pytest setup
├── requirements.txt
├── pytest.ini                 # Test runner config + HTML report
│
├── pages/                     # Page Object Model (POM)
│   ├── login_page.py          # Login page locators & actions
│   └── dashboard_page.py      # Dashboard locators & actions
│
├── utils/
│   └── driver.py              # WebDriver factory (Chrome / Firefox)
│
├── tests/
│   ├── test_api_banking.py    # 11 API test cases (TC_API_001–011)
│   └── test_ui_banking.py     # 8 UI test cases  (TC_UI_001–008)
│
├── reports/                   # Auto-generated HTML test reports
└── .github/workflows/
    └── test.yml               # GitHub Actions CI
```

---

## ✅ Test Cases

### API Tests (`test_api_banking.py`) — 11 Test Cases

| ID | Description | Expected |
|----|-------------|----------|
| TC_API_001 | Valid login returns token | HTTP 200 + token in response |
| TC_API_002 | Missing password returns error | HTTP 400 |
| TC_API_003 | Invalid credentials rejected | HTTP 400 |
| TC_API_004 | New user registration | HTTP 200 + token |
| TC_API_005 | User list returns valid schema | Paginated JSON with `data`, `total`, `page` |
| TC_API_006 | Single user has correct fields | `id`, `email`, `first_name`, `last_name` present |
| TC_API_007 | Non-existent user returns 404 | HTTP 404 |
| TC_API_008 | Pagination returns different sets | Page 1 ≠ Page 2 users |
| TC_API_009 | Create transaction record | HTTP 201 + `id` + `createdAt` |
| TC_API_010 | Response time under 3 seconds | elapsed < 3.0s |
| TC_API_011 | Content-Type is JSON | `application/json` in header |

### UI Tests (`test_ui_banking.py`) — 8 Test Cases

| ID | Description | Expected |
|----|-------------|----------|
| TC_UI_001 | Valid login reaches dashboard | URL contains `Managerhomepage` |
| TC_UI_002 | Empty username shows validation | Page does not navigate |
| TC_UI_003 | Invalid credentials rejected | Dashboard not loaded |
| TC_UI_004 | Login page title correct | Title contains "Guru99" |
| TC_UI_005 | Dashboard welcome message visible | Marquee text not empty |
| TC_UI_006 | All navigation links present | 6 core banking links visible |
| TC_UI_007 | Fund Transfer page loads | Correct URL/title after click |
| TC_UI_008 | Logout redirects to login | Returns to `index.php` |

---

## 🚀 How to Run

### 1. Clone & Install

```bash
git clone https://github.com/YOUR_USERNAME/banking-qa-automation.git
cd banking-qa-automation
pip install -r requirements.txt
```

### 2. Run All Tests

```bash
pytest
```

### 3. Run Only API Tests (no browser needed)

```bash
pytest tests/test_api_banking.py -v
```

### 4. Run Only UI Tests

```bash
pytest tests/test_ui_banking.py -v
```

### 5. View HTML Report

After running, open:
```
reports/test_report.html
```

---

## 🔧 Configuration

Edit `config.py` to change browser, headless mode, or credentials:

```python
BROWSER  = "chrome"    # or "firefox"
HEADLESS = False       # True = run without opening browser
TIMEOUT  = 10          # seconds for element waits
```

> **Note:** Guru99 Demo Bank resets credentials daily. Get fresh credentials at  
> [https://demo.guru99.com/bank/](https://demo.guru99.com/bank/) and update `VALID_USER` / `VALID_PASS` in `config.py`.

---

## 🤖 CI/CD – GitHub Actions

API tests run automatically on every push to `main`.  
See `.github/workflows/test.yml` — reports are uploaded as build artifacts.

---

## 🛠️ Tech Stack

- **Python 3.x**
- **Selenium 4** – browser automation
- **webdriver-manager** – auto-installs ChromeDriver/GeckoDriver
- **Pytest** – test runner
- **pytest-html** – HTML test reports
- **Requests** – HTTP API testing
- **GitHub Actions** – CI pipeline
- **Page Object Model (POM)** – maintainable UI test architecture

---

## 📌 Key QA Concepts Demonstrated

- ✅ Page Object Model (POM) for maintainable UI tests
- ✅ API schema validation (field presence, data types)
- ✅ Negative testing (invalid credentials, missing fields, 404s)
- ✅ Performance testing (response time threshold)
- ✅ Session & security testing (logout, unauthorised access)
- ✅ Cross-layer testing (UI + API in same suite)
- ✅ Structured defect documentation style (TC ID, expected vs actual)
- ✅ CI/CD integration with GitHub Actions

---

*Built as part of QA Engineering portfolio — targeting BFSI domain automation roles.*
