from flask import Flask

app = Flask(__name__)

@app.route("/login")
def login_page():
    return "这是一个登录页面"