from flask import Flask, request, jsonify

app = Flask(__name__)


@app.route('/checkout', methods=['POST'])
def checkout():
    data = request.get_json() or {}
    items = data.get('items', [])
    total = 0
    for it in items:
        price = it.get('price', 0)
        qty = it.get('quantity', 0)
        try:
            total += float(price) * float(qty)
        except Exception:
            continue
    return jsonify({'total': int(total) if total.is_integer() else total})


if __name__ == '__main__':
    app.run(port=5000)
