import json
import pytest
from webhook_server import app, analyse_and_alert, classify_moneyness


@pytest.fixture
def client():
    app.config["TESTING"] = True
    with app.test_client() as c:
        yield c


# --- unit tests ---

def test_classify_atm():
    assert classify_moneyness("CALL", 22000, 22000) == "ATM"
    assert classify_moneyness("CALL", 22030, 22000) == "ATM"


def test_classify_call_itm():
    assert classify_moneyness("CALL", 22200, 22000) == "ITM"


def test_classify_call_otm():
    assert classify_moneyness("CALL", 21800, 22000) == "OTM"


def test_classify_put_itm():
    assert classify_moneyness("PUT", 21800, 22000) == "ITM"


def test_classify_put_otm():
    assert classify_moneyness("PUT", 22200, 22000) == "OTM"


def test_analyse_returns_fields():
    result = analyse_and_alert("CALL", 22000, 21900)
    assert result["signal"] == "CALL"
    assert result["moneyness"] == "ITM"
    assert result["intrinsic_value"] == 100.0
    assert "timestamp" in result


# --- endpoint tests ---

def test_health(client):
    r = client.get("/health")
    assert r.status_code == 200
    assert r.get_json()["status"] == "ok"


def test_valid_call(client):
    payload = {"signal": "CALL", "nifty": 22000, "strike": 21900}
    r = client.post("/webhook", data=json.dumps(payload), content_type="application/json")
    assert r.status_code == 200
    body = r.get_json()
    assert body["moneyness"] == "ITM"


def test_valid_put(client):
    payload = {"signal": "PUT", "nifty": 21800, "strike": 22000}
    r = client.post("/webhook", data=json.dumps(payload), content_type="application/json")
    assert r.status_code == 200
    assert r.get_json()["moneyness"] == "ITM"


def test_lowercase_signal_normalised(client):
    payload = {"signal": "call", "nifty": 22000, "strike": 22100}
    r = client.post("/webhook", data=json.dumps(payload), content_type="application/json")
    assert r.status_code == 200


def test_missing_field(client):
    r = client.post("/webhook", data=json.dumps({"signal": "CALL", "nifty": 22000}),
                    content_type="application/json")
    assert r.status_code == 400


def test_invalid_signal(client):
    payload = {"signal": "BUY", "nifty": 22000, "strike": 22000}
    r = client.post("/webhook", data=json.dumps(payload), content_type="application/json")
    assert r.status_code == 400


def test_non_json_body(client):
    r = client.post("/webhook", data="not json", content_type="text/plain")
    assert r.status_code == 400
