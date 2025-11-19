from selenium import webdriver
from selenium.webdriver.chrome.service import Service
import threading
import time
import socket
from app import app


def wait_for_port(host, port, timeout=5.0):
    end = time.time() + timeout
    while time.time() < end:
        try:
            with socket.create_connection((host, port), timeout=1):
                return True
        except OSError:
            time.sleep(0.1)
    return False


def _run_app():
    app.run(host='127.0.0.1', port=5000, debug=False, use_reloader=False)


def test_login_page():
    # 在守护线程中启动 Flask 服务（测试结束时随进程退出）
    server = threading.Thread(target=_run_app, daemon=True)
    server.start()

    # 等待服务就绪
    assert wait_for_port('127.0.0.1', 5000, timeout=5), "Flask server did not start"

    # 告诉 Selenium 驱动程序的确切位置
    service = Service(executable_path="chromedriver.exe")

    # 使用这个 service 来启动 Chrome
    driver = webdriver.Chrome(service=service)
    try:
        driver.get("http://127.0.0.1:5000/login")
        assert "登录" in driver.page_source
    finally:
        driver.quit()
