from flask import Flask, jsonify

app = Flask(__name__)

@app.route("/api/health")
def health():
    return jsonify(status="ok")

@app.route("/api/square/<int:n>")
def square(n):
    return jsonify(result=n * n)
