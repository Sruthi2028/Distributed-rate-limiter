from flask import Flask, request, jsonify
from rate_limiter import is_allowed

app = Flask(__name__)

# Main API endpoint
@app.route("/api")
def api():

    user = request.args.get("user", "anonymous")

    allowed = is_allowed(user)

    if allowed:
        return jsonify({
            "status": "allowed",
            "user": user
        }), 200
    else:
        return jsonify({
            "status": "blocked",
            "reason": "rate limit exceeded",
            "user": user
        }), 429


# Health check endpoint (used in production systems)
@app.route("/health")
def health():
    return jsonify({
        "status": "server running"
    }), 200


if __name__ == "__main__":
    app.run(port=5000)