# 3.14 作业示例

包含一个简单的 Flask `/checkout` 服务和两个 pytest 测试：

- `tests/test_checkout_integration.py`：以子进程启动 Flask 并通过 HTTP 请求测试（模拟真实请求）。
- `tests/test_checkout_unit.py`：使用 Flask `test_client()` 的快速单元测试（推荐，稳定且更快）。

运行步骤（PowerShell）：

```powershell
python -m venv .venv; .\.venv\Scripts\Activate.ps1
pip install -r requirements.txt
pytest --html=report.html --self-contained-html
```

提示：如果集成测试偶发失败，尝试把 `time.sleep(1)` 增大到 `2` 秒或使用 `test_client()` 的单元测试。
