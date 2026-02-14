from flask import Flask, jsonify, request
from prometheus_client import Counter, generate_latest, CONTENT_TYPE_LATEST

app = Flask(__name__)
requests_total = Counter("requests_total", "Total HTTP requests", ["service", "path"])

SERVICE = "catalog"

SONGS = [
    {"id": 1, "title": "Lose Yourself", "artist": "Eminem"},
    {"id": 2, "title": "Numb", "artist": "Linkin Park"},
    {"id": 3, "title": "Blinding Lights", "artist": "The Weeknd"},
]

@app.before_request
def inc():
    requests_total.labels(service=SERVICE, path=request.path).inc()

@app.get("/health")
def health():
    return jsonify(status="ok", service=SERVICE)

@app.get("/songs")
def songs():
    return jsonify(items=SONGS)

@app.get("/metrics")
def metrics():
    return generate_latest(), 200, {"Content-Type": CONTENT_TYPE_LATEST}

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=8000)
