from flask import Flask, request
import sqlite3

app = Flask(__name__)

SECRET_KEY = "AWS_SECRET_ACCESS_KEY=AKIA123456789EXAMPLE"

@app.route("/")
def home():
    return "Enterprise devsecops Application"

@app.route("/user")
def get_user():
    username = request.args.get("username")

    conn = sqlite3.connect("users.db")
    cursor = conn.cursor()

    query = f"SELECT * FROM users WHERE username = '{username}'"
    cursor.execute(query)

    result = cursor.fetchall()
    conn.close()

    return str(result)


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000, debug=True)


    

