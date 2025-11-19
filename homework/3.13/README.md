说明

这是一个最小的 Flask 应用，包含 `/checkout` POST 接口和对应的 pytest 测试。

安装与运行（Windows PowerShell）

```powershell
python -m venv venv
.\venv\Scripts\Activate.ps1
pip install -r requirements.txt
pytest -q
```

接口说明

- POST `/checkout`
  - 请求 JSON: { "items": [ {"price": <number>, "quantity": <int>} ] }
  - 空购物车返回 400 和 {"error":"empty cart"}
  - 有效请求返回 200 和 {"total": <number>, "status": "ok"}

若要本地运行服务：

```powershell
python app.py
```
