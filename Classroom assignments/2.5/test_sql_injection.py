import os
import sys
import time
import socket
import subprocess
import requests
import pytest

ROOT_DIR = os.path.dirname(__file__)
HOST = "127.0.0.1"
PORT = 5001
URL = f"http://{HOST}:{PORT}/login"


def _is_port_open(host, port, timeout=0.5):
    try:
        with socket.create_connection((host, port), timeout=timeout):
            return True
    except Exception:
        return False


@pytest.fixture(scope="module")
def server_process():
    """Start the test server (run.py) on `PORT` if not already running.

    If a server is already listening on the port, reuse it and don't terminate.
    """
    started_proc = None

    if _is_port_open(HOST, PORT):
        # Port already in use; assume server available and reuse it
        yield None
        return

    # Start the server process
    cmd = [sys.executable, "run.py"]
    proc = subprocess.Popen(cmd, cwd=ROOT_DIR, stdout=subprocess.PIPE, stderr=subprocess.PIPE)
    started_proc = proc

    # wait for server to become reachable
    deadline = time.time() + 10.0
    while time.time() < deadline:
        if _is_port_open(HOST, PORT):
            break
        time.sleep(0.1)
    else:
        # failed to start
        proc.terminate()
        raise RuntimeError("Test server failed to start on port %s" % PORT)

    yield proc

    # Teardown: only stop if we started it
    if started_proc is not None:
        try:
            started_proc.terminate()
            started_proc.wait(timeout=5)
        except Exception:
            started_proc.kill()


def test_sql_injection(server_process):
    payload = {"username": "' OR '1=1--'", "password": "xxx"}
    res = requests.post(URL, json=payload, timeout=5)

    assert res.status_code == 400 or "error" in res.text.lower()