from flask import jsonify
from app.dao.SportDAO import SportDAO


class SportsHandler:
    def map_to_dict(self, sport, exercises):
        result = {}
        result["id"] = sport[0]
        result["name"] = sport[1]
        result["gender"] = sport[2]
        result["venue"] = sport[3]
        if exercises:
            result["exercises"] = exercises
        return result

    def exercise_to_dict(self, exercise):
        result = {}
        result["id"] = exercise[0]
        result["alter_id"] = exercise[1]
        result["name"] = exercise[2]
        result["force"] = exercise[3]
        result["level"] = exercise[4]
        result["mechanic"] = exercise[5]
        result["equipment"] = exercise[6]
        result["category"] = exercise[7]
        return result

    # added right now by Francisco
    def exercise_coreAttr_to_dict(self, exercise):
        """
        Returns only the core attributes of an exercise (id and name)
        """
        return {"id": exercise[0], "name": exercise[2]}

    def get_all_sports(self):
        dao = SportDAO(False)

        sports = dao.get_all_sports()

        result_sports = []

        for sport in sports:
            obj = self.map_to_dict(sport, None)
            result_sports.append(obj)

        return jsonify(result_sports), 200

    def get_sport_by_id(self, id):
        dao = SportDAO(False)

        sport = dao.get_sport_by_id(id)
        exercises = dao.get_exercises_by_sport(id)

        result_exercises = []

        for exercise in exercises:
            obj = self.exercise_coreAttr_to_dict(exercise)
            result_exercises.append(obj)

        if not sport:
            return jsonify("Invalid ID. Record not found."), 404
        else:
            result_sport = self.map_to_dict(sport, result_exercises)
            return jsonify(result_sport), 200

    def create_sport(self, json):
        try:
            name = json["name"]
            gender = json["gender"]
            venue = json["venue"]
        except KeyError:
            return jsonify("Missing parameters in request"), 400

        dao = SportDAO(False)

        pid = dao.create_sport(name, gender, venue)
        if not pid:
            return jsonify("Server Error"), 500
        else:
            json["id"] = pid
            return jsonify(json), 201

    def update_sport_by_id(self, id, json):
        try:
            name = json["name"]
            gender = json["gender"]
            venue = json["venue"]
        except KeyError:
            return jsonify("Missing parameters in request"), 400

        dao = SportDAO(False)

        pid = dao.update_sport_by_id(id, name, gender, venue)

        if not pid:
            return jsonify("Server Error"), 500
        else:
            json["id"] = pid
            return jsonify(json), 200

    def delete_sport_by_id(self, id):
        dao = SportDAO(False)

        deleted_sport_id = dao.delete_sport_by_id(id)

        if not deleted_sport_id:
            return jsonify("Invalid ID. Record not found."), 404
        else:
            return jsonify("No Content"), 204

    def map_to_sport_popularity(self, team):
        result = {}
        result["sport"] = team[0]
        result["athlete_count"] = team[1]
        return result

    def get_sport_popularity(self):
        dao = SportDAO(False)

        teams = dao.get_sport_popularity()

        result_teams = []

        for team in teams:
            obj = self.map_to_sport_popularity(team)
            result_teams.append(obj)

        return jsonify(result_teams), 200
