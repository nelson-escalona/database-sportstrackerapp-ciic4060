from flask import Flask, request, jsonify, Blueprint

from app.handlers.login import LoginHandler

login_route = Blueprint("login", __name__)

@login_route.route("/login", methods=["GET", "POST"])
def login():
    if request.method == "GET":
        return LoginHandler().check_login(request.json)
    elif request.method == "POST":
        return LoginHandler().create_user(request.json)
