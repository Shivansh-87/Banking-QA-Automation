"""
tests/test_api_banking.py
─────────────────────────────────────────────────────────────────────────────
API Test Suite – Banking Simulation
Uses free public APIs (JSONPlaceholder + HTTPBin) — no API key required.

Test IDs  : TC_API_001 – TC_API_014
Covers    : Authentication, Account retrieval, Transactions, Performance,
            Error handling, Response schema, Headers, KYC update, Delete
─────────────────────────────────────────────────────────────────────────────
"""
import pytest
import requests
import time

USERS_API = "https://jsonplaceholder.typicode.com"
HTTPBIN   = "https://httpbin.org"


class TestAuthentication:

    def test_TC_API_001_post_login_returns_201(self):
        """TC_API_001: Simulated login POST should return HTTP 201."""
        resp = requests.post(f"{USERS_API}/posts", json={
            "username": "manager_001",
            "password": "SecureBank@123"
        })
        assert resp.status_code == 201
        assert "id" in resp.json()

    def test_TC_API_002_empty_login_body_handled(self):
        """TC_API_002: Login with empty body should not crash the server."""
        resp = requests.post(f"{USERS_API}/posts", json={})
        assert resp.status_code == 201
        assert resp.json() is not None

    def test_TC_API_003_invalid_endpoint_returns_404(self):
        """TC_API_003: Non-existent endpoint should return 404."""
        resp = requests.get(f"{USERS_API}/invalid_banking_endpoint")
        assert resp.status_code == 404

    def test_TC_API_004_api_served_over_https(self):
        """TC_API_004: API must be served over HTTPS (mandatory for banking security)."""
        resp = requests.get(f"{HTTPBIN}/get")
        assert resp.status_code == 200
        assert resp.url.startswith("https://")


class TestAccountRetrieval:

    def test_TC_API_005_get_all_accounts_returns_list(self):
        """TC_API_005: GET /users should return a non-empty list."""
        resp = requests.get(f"{USERS_API}/users")
        assert resp.status_code == 200
        data = resp.json()
        assert isinstance(data, list)
        assert len(data) > 0

    def test_TC_API_006_single_account_has_required_fields(self):
        """TC_API_006: Account object must contain id, name, email, phone, address."""
        resp = requests.get(f"{USERS_API}/users/1")
        assert resp.status_code == 200
        user = resp.json()
        for field in ["id", "name", "email", "phone", "address"]:
            assert field in user, f"Missing field: {field}"

    def test_TC_API_007_nonexistent_account_returns_404(self):
        """TC_API_007: Account ID 9999 does not exist — must return 404."""
        resp = requests.get(f"{USERS_API}/users/9999")
        assert resp.status_code == 404

    def test_TC_API_008_all_account_emails_valid_format(self):
        """TC_API_008: Every account email must contain '@' (format validation)."""
        resp = requests.get(f"{USERS_API}/users")
        assert resp.status_code == 200
        bad = [u["email"] for u in resp.json() if "@" not in u.get("email", "")]
        assert not bad, f"Invalid emails: {bad}"


class TestTransactionSimulation:

    def test_TC_API_009_create_fund_transfer_record(self):
        """TC_API_009: POST simulates creating a fund transfer transaction."""
        payload = {
            "title": "Fund Transfer",
            "body": "Transfer INR 5000 from Account 1001 to Account 1002",
            "userId": 1
        }
        resp = requests.post(f"{USERS_API}/posts", json=payload)
        assert resp.status_code == 201
        body = resp.json()
        assert "id" in body
        assert body["title"] == "Fund Transfer"

    def test_TC_API_010_response_time_under_3_seconds(self):
        """TC_API_010: API must respond in under 3 seconds (performance check)."""
        start = time.time()
        resp = requests.get(f"{USERS_API}/users/1")
        elapsed = time.time() - start
        assert resp.status_code == 200
        assert elapsed < 3.0, f"Too slow: {elapsed:.2f}s"

    def test_TC_API_011_get_transaction_history_by_account(self):
        """TC_API_011: GET /posts?userId=1 simulates fetching transaction history."""
        resp = requests.get(f"{USERS_API}/posts", params={"userId": 1})
        assert resp.status_code == 200
        txns = resp.json()
        assert isinstance(txns, list)
        assert len(txns) > 0
        assert all(t["userId"] == 1 for t in txns)


class TestResponseHeaders:

    def test_TC_API_012_content_type_is_json(self):
        """TC_API_012: Response must declare Content-Type: application/json."""
        resp = requests.get(f"{USERS_API}/users/1")
        ct = resp.headers.get("Content-Type", "")
        assert "application/json" in ct, f"Bad Content-Type: {ct}"

    def test_TC_API_013_update_kyc_details(self):
        """TC_API_013: PUT simulates updating customer KYC details."""
        payload = {"id": 1, "name": "Shivansh Saini", "email": "shivansh@bank.com"}
        resp = requests.put(f"{USERS_API}/users/1", json=payload)
        assert resp.status_code == 200
        assert resp.json()["name"] == "Shivansh Saini"

    def test_TC_API_014_delete_account(self):
        """TC_API_014: DELETE simulates closing an account."""
        resp = requests.delete(f"{USERS_API}/posts/1")
        assert resp.status_code == 200
