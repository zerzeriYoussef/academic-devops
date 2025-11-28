from flask import Flask, Response
from prometheus_client import Counter, Gauge, generate_latest, CONTENT_TYPE_LATEST

app = Flask(__name__)

# Prometheus metrics
request_count = Counter('service_a_requests_total', 'Total number of requests to Service A')
service_up = Gauge('service_a_up', 'Service A is up (1) or down (0)')

# Set service as up initially
service_up.set(1)

@app.route("/")
def home():
    request_count.inc()
    return "Hello from Service A!"

@app.route("/metrics")
def metrics():
    return Response(generate_latest(), mimetype=CONTENT_TYPE_LATEST)

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)