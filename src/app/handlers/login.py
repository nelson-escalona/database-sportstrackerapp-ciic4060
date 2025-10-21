from flask import jsonify
import bcrypt

# from api_development.CRUD_API.DAO.AthleteDAO import AthleteDAO
from app.dao.LoginDAO import LoginDAO

class LoginHandler:
    def map_to_dict(self, user):
        result = {}
        result["id"] = user[0]
        result["username"] = user[1]
        result["first_name"] = user[2]
        result["last_name"] = user[3]
        result["email"] = user[4]
        return result

    def check_login(self, json):
        try:
            username = json["username"]
            password = json["password"]  # plain-text password from frontend
        except KeyError:
            return jsonify("Missing parameters in request"), 400

        dao = LoginDAO(False)
        user_password = dao.get_login(username)  #  stored hashed password

        if user_password == "username_invalid":
            return jsonify({"message": "Invalid Username", "success": False}), 404
        else:
            # 🔐 Compare plain password to stored hashed password
            if bcrypt.checkpw(password.encode("utf-8"), user_password.encode("utf-8")):
                return jsonify({"message": "Login Successful", "success": True}), 200
            else:
                return jsonify({"message": "Invalid password", "success": False}), 200

    def create_user(self, json):
        try:
            username = json["username"]
            password = json["password"]
            first_name = json["first_name"]
            last_name = json["last_name"]
            email = json["email"]
        except KeyError:
            return jsonify("Missing parameters in request"), 400

        dao = LoginDAO(False)

        username_taken = dao.check_username(username)

        if username_taken:
            return jsonify({"message": "Username already taken", "success": False}), 409
        else:
            pid = dao.create_user(username, password, first_name, last_name, email)
            if not pid:
                return jsonify("Server Error"), 500
            else:
                json["id"] = pid
                return jsonify(json), 201
