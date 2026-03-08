# from flask import Flask, request

# app = Flask(__name__)

# @app.route("/")
# def home():
#     return "DevSecOps Demo App Running"

# @app.route("/login")
# def login():
#     user = request.args.get("user")
#     return f"Hello {user}"

# @app.route("/search")
# def search():
#     query = request.args.get("q")
#     return f"Results for {query}"

# if __name__ == "__main__":
#     app.run(host="0.0.0.0", port=5000)

from flask import Flask, request, jsonify, abort
from markupsafe import escape
import re

app = Flask(__name__)

# Simple username validation
USERNAME_REGEX = r"^[a-zA-Z0-9_]{3,20}$"

def validate_username(username):
    if not username:
        return False
    return re.match(USERNAME_REGEX, username)


def validate_query(query):
    if not query:
        return False
    if len(query) > 100:
        return False
    return True


@app.after_request
def apply_security_headers(response):
    response.headers["X-Content-Type-Options"] = "nosniff"
    response.headers["X-Frame-Options"] = "DENY"
    response.headers["X-XSS-Protection"] = "1; mode=block"
    response.headers["Content-Security-Policy"] = "default-src 'self'"
    return response


@app.route("/", methods=["GET"])
def home():
    return jsonify({
        "message": "DevSecOps Secure Demo App Running"
    })


@app.route("/login", methods=["GET"])
def login():

    user = request.args.get("user", "")

    if not validate_username(user):
        abort(400, description="Invalid username")

    safe_user = escape(user)

    return jsonify({
        "message": f"Hello {safe_user}"
    })


@app.route("/search", methods=["GET"])
def search():

    query = request.args.get("q", "")

    if not validate_query(query):
        abort(400, description="Invalid search query")

    safe_query = escape(query)

    return jsonify({
        "results": f"Results for {safe_query}"
    })


@app.errorhandler(400)
def bad_request(e):
    return jsonify({
        "error": "Bad Request",
        "message": str(e)
    }), 400


@app.errorhandler(404)
def not_found(e):
    return jsonify({
        "error": "Not Found"
    }), 404


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)