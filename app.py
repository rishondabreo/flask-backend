from flask import Flask, jsonify
from connections import coll
import os

app = Flask(__name__)
PORT = int(os.environ.get("PORT", 8000))


@app.route("/")
def index():
    return jsonify({"message": "Backend is running"})


@app.route("/api/get")
def api_get():
    names = coll.find()
    result = [name["value"] for name in names]
    return jsonify({"data": result})


@app.route("/api/add/<name>")
def add(name):
    coll.insert_one({"value": name})
    return jsonify({"message": f"{name} Added"})


if __name__ == "__main__":
    app.run(debug=True, port=PORT, host="0.0.0.0")
