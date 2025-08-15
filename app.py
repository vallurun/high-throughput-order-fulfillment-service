from flask import Flask, request, jsonify
import os
from uuid import uuid4

app = Flask(__name__)

# In-memory store for local development.
ORDERS = {}

@app.route("/health", methods=["GET"])
def health():
    return jsonify({"status": "ok"})

@app.route("/orders", methods=["POST"])
def create_order():
    body = request.get_json(force=True)
    order_id = str(uuid4())
    ORDERS[order_id] = {
        "id": order_id,
        "items": body.get("items", []),
        "status": "CREATED",
        "route": body.get("route", "auto"),
    }
    return jsonify(ORDERS[order_id]), 201

@app.route("/orders/<order_id>", methods=["GET"])
def get_order(order_id):
    order = ORDERS.get(order_id)
    if not order:
        return jsonify({"error": "not found"}), 404
    return jsonify(order)

@app.route("/orders/<order_id>", methods=["PUT"])
def update_order(order_id):
    order = ORDERS.get(order_id)
    if not order:
        return jsonify({"error": "not found"}), 404
    body = request.get_json(force=True)
    order["status"] = body.get("status", order["status"])
    order["route"] = body.get("route", order["route"])
    return jsonify(order)

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=int(os.getenv("PORT", "5000")))
