from flask import Flask, jsonify, request
from prometheus_client import Counter, generate_latest, CONTENT_TYPE_LATEST

app = Flask(__name__)
requests_total = Counter("requests_total", "Total HTTP requests", ["service", "path"])

SERVICE = "auth"

@app.before_request
def inc():
    requests_total.labels(service=SERVICE, path=request.path).inc()

@app.get("/health")
def health():
    return jsonify(status="ok", service=SERVICE)

@app.post("/login")
def login():
    # Demo: return fake token
    return jsonify(token="demo-token-123", user="shay")

@app.get("/metrics")
def metrics():
    return generate_latest(), 200, {"Content-Type": CONTENT_TYPE_LATEST}

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=8000)
