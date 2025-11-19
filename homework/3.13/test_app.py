import pytest
from app import app

@pytest.fixture
def client():
    app.config['TESTING'] = True
    with app.test_client() as c:
        yield c


def test_checkout_empty_cart(client):
    resp = client.post('/checkout', json={})
    assert resp.status_code == 400
    data = resp.get_json()
    assert data == {"error": "empty cart"}


def test_checkout_success(client):
    payload = {
        "items": [
            {"price": 10.5, "quantity": 2},
            {"price": 3, "quantity": 1}
        ]
    }
    resp = client.post('/checkout', json=payload)
    assert resp.status_code == 200
    data = resp.get_json()
    assert data["status"] == "ok"
    assert data["total"] == pytest.approx(24.0)
