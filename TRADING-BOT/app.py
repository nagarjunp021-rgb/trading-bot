from flask import Flask, render_template, request
from bot.orders import place_order
from bot.logging_config import setup_logging

setup_logging()

app = Flask(__name__)

@app.route("/", methods=["GET", "POST"])
def index():
    result = None
    error = None

    if request.method == "POST":
        symbol = request.form.get("symbol")
        side = request.form.get("side")
        order_type = request.form.get("type")
        quantity = float(request.form.get("quantity"))
        price = request.form.get("price")

        try:
            if order_type == "LIMIT":
                price = float(price)
            else:
                price = None

            order = place_order(symbol, side, order_type, quantity, price)

            result = {
                "orderId": order.get("orderId"),
                "status": order.get("status"),
                "executedQty": order.get("executedQty")
            }

        except Exception as e:
            error = str(e)

    return render_template("index.html", result=result, error=error)

if __name__ == "__main__":
    app.run(debug=True)