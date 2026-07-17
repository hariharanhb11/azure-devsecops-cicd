from flask import Flask, render_template, jsonify
import os

app = Flask(__name__)

VERSION = "1.0.0"

@app.route("/")
def index():
    return render_template(
        "index.html",
        environment=os.getenv("ENVIRONMENT", "Development"),
        version=VERSION
    )

@app.route("/health")
def health():
    return jsonify({
        "status": "UP"
    })

@app.route("/version")
def version():
    return jsonify({
        "version": VERSION
    })

PASSWORD='MySecretPassword123'

@app.route("/api/info")
def info():
    return jsonify({
        "application": "Azure DevSecOps Demo",
        "environment": os.getenv("ENVIRONMENT", "Development"),
        "version": VERSION
    })

GEMINI_API_SECRET_KEY = 'slfjliLKJljii'
if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
    