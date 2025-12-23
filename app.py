
from flask import Flask, request, jsonify
from flask_cors import CORS
from datetime import datetime
import json

app = Flask(__name__)
CORS(app)

cards = []

STANDARD_FIELDS = ["name", "company", "email", "phone", "date"]

@app.route("/api/admin/add", methods=["POST"])
def add_card():
    data = request.json
    data["date"] = data.get("date", datetime.now().strftime("%Y-%m-%d"))
    cards.append(data)
    return {"status": "added"}

@app.route("/api/search")
def search():
    q = request.args.get("q", "").lower()
    return jsonify([c for c in cards if q in json.dumps(c).lower()])

@app.route("/api/cards")
def all_cards():
    return jsonify(cards)

@app.route("/api/fields")
def fields():
    return jsonify(STANDARD_FIELDS)

if __name__ == "__main__":
    app.run()
