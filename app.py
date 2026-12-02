from flask import Flask, jsonify

app = Flask(__name__)

@app.get("/")
def home():
    return jsonify({
        "status": "ok",
        "message": "Hello from CI/CD on AWS Ubuntu!",
        "version": "1.0"
    }), 200

@app.get("/health")
def health():
    return jsonify({"status": "healthy"}), 200
