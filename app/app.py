from flask import Flask, request

app = Flask(__name__)

@app.route("/")
def home():
    return "DevSecOps Demo App Running"

@app.route("/login")
def login():
    user = request.args.get("user")
    return f"Hello {user}"

@app.route("/search")
def search():
    query = request.args.get("q")
    return f"Results for {query}"

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)