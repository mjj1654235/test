import multiprocessing
import time
import requests


def run_server():
    # import inside function so child process can import this module safely
    from app.checkout_service import app
    app.run(port=5000)


def test_checkout_total_integration():
    p = multiprocessing.Process(target=run_server)
    p.start()
    time.sleep(1)

    data = {"items": [{"price": 20, "quantity": 3}]}
    res = requests.post("http://127.0.0.1:5000/checkout", json=data)
    assert res.status_code == 200
    assert res.json().get('total') == 60

    p.terminate()
    p.join()
