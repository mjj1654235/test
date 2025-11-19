from app.checkout_service import app


def test_checkout_total_unit():
    client = app.test_client()
    data = {"items": [{"price": 20, "quantity": 3}]}
    res = client.post('/checkout', json=data)
    assert res.status_code == 200
    assert res.get_json().get('total') == 60
