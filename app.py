from flask import Flask, request, jsonify
import yfinance as yf

app = Flask(__name__)

@app.route("/get_market_data", methods=["GET"])
def get_market_data():
    symbol = request.args.get("symbol")
    interval = request.args.get("interval", "1d")
    limit = int(request.args.get("limit", 20))

    if not symbol:
        return jsonify({"error": "Missing symbol"}), 400

    try:
        ticker = yf.Ticker(symbol)
        hist = ticker.history(period="1mo", interval=interval)

        candles = hist.tail(limit).reset_index().to_dict(orient="records")

        return jsonify({
            "symbol": symbol,
            "candles": candles
        })
    except Exception as e:
        return jsonify({"error": str(e)}), 500


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
