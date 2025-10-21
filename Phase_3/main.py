from flask import Flask, request, jsonify
from flask_cors import CORS

from handler.login import LoginHandler

app = Flask(__name__)
CORS(app)


@app.route("/login", methods=["GET", "POST"])
def athlete():
    if request.method == "GET":
        return LoginHandler().check_login(request.json)
    elif request.method == "POST":
        return LoginHandler().create_user(request.json)


if __name__ == "__main__":
    app.run(debug=True)
