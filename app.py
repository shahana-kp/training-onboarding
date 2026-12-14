
import os
import socket

from flask import Flask, jsonify

app = Flask(__name__)


@app.route("/")
def home():
    hostname = socket.gethostname()
    training_day = os.getenv("TRAINING_DAY", "not-set")
    return f"Hostname: {hostname}, Training Day: {training_day}"


@app.route("/health")
def health():
    return jsonify({"status": "ok"})


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
