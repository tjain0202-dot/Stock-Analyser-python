from flask import Flask, render_template, request, redirect, url_for
from utils.stock_utils import get_stock_quote, get_daily_graph_data

app = Flask(__name__)


@app.route("/", methods=["GET", "POST"])
def index():
    if request.method == "POST":
        symbol = request.form.get("symbol", "").strip()

        if symbol == "":
            return render_template("index.html", error="Please enter a stock symbol.")

        return redirect(url_for("result", symbol=symbol))

    return render_template("index.html")


@app.route("/result/<symbol>")
def result(symbol):
    data = get_stock_quote(symbol)

    if data is None:
        return render_template("index.html", error="Stock not found or API limit reached.")

    return render_template("index.html", data=data)


@app.route("/graph/<symbol>")
def graph(symbol):
    graph_data = get_daily_graph_data(symbol)

    if graph_data is None:
        return "Graph data not available."

    return render_template("graph.html", symbol=symbol.upper(), graph_data=graph_data)


if __name__ == "__main__":
    app.run(debug=True)