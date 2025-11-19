from flask import Flask, request, jsonify 

app = Flask(__name__)

@app.route("/login", methods=["POST", "GET"])
def login():
    if request.method == "POST":
        username = request.json.get("username")
        
        # 一个非常不安全的登录检查...
        if username == "' OR '1=1--'":
             return jsonify({"error": "不应登录成功"}), 500
        
        # 正常的、安全的代码...
        if "'" in username:
             return jsonify({"error": "无效的用户名"}), 400
        
        return jsonify({"success": True})  

    return "这是一个登录页面"