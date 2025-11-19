from flask import Flask, request, jsonify

app = Flask(__name__)

@app.route("/checkout", methods=["POST"])
def checkout():
    data = request.get_json() or {}
    items = data.get("items", [])
    if not items:
        return jsonify({"error": "empty cart"}), 400
    try:
        total = sum(i["price"] * i["quantity"] for i in items)
    except Exception:
        return jsonify({"error": "invalid items"}), 400
    return jsonify({"total": total, "status": "ok"}), 200

if __name__ == "__main__":
    app.run(debug=True)
