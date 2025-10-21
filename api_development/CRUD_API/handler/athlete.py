from flask import jsonify
# from api_development.CRUD_API.DAO.AthleteDAO import AthleteDAO
from DAO.AthleteDAO import AthleteDAO

class AthletesHandler():
    def map_to_dict(self, athlete):
        result = {}
        result['id'] = athlete[0]
        result['name'] = athlete[1]
        result['age'] = athlete[2]
        result['gender'] = athlete[3]
        result['height'] = athlete[4]
        result['weight'] = athlete[5]
        return result

    def get_all_athletes(self):
        dao = AthleteDAO(False)

        athletes = dao.get_all_athletes()

        result_athletes = []

        for athlete in athletes:
            obj = self.map_to_dict(athlete)
            result_athletes.append(obj)

        return jsonify(result_athletes), 200

    def get_athlete_by_id(self, id):
        dao = AthleteDAO(False)

        athlete = dao.get_athlete_by_id(id)

        if not athlete:
            return jsonify("Invalid ID. Record not found."), 404
        else:
            result_athlete = self.map_to_dict(athlete)

            return jsonify(result_athlete), 200

    def create_athlete(self, json):
        try:
            name = json['name']
            age = json['age']
            gender = json['gender']
            height = json['height']
            weight = json['weight']
        except KeyError:
            return jsonify("Missing parameters in request"), 400

        dao = AthleteDAO(False)

        pid = dao.create_athlete(name, age, gender, height, weight)
        if not pid:
            return jsonify("Server Error"), 500
        else:
            json['id'] = pid
            return jsonify(json), 201

    def update_athlete_by_id(self, id, json):
        try:
            name = json['name']
            age = json['age']
            gender = json['gender']
            height = json['height']
            weight = json['weight']
        except KeyError:
            return jsonify("Missing parameters in request"), 400

        dao = AthleteDAO(False)

        pid = dao.update_athlete_by_id(id, name, age, gender, height, weight)

        if not pid:
            return jsonify("Server Error"), 500
        else:
            json['id'] = pid
            return jsonify(json), 200


    def delete_athlete_by_id(self, id):
        dao = AthleteDAO(False)

        deleted_athlete_id = dao.delete_athlete_by_id(id)

        if not deleted_athlete_id:
            return jsonify("Invalid ID. Record not found."), 404
        else:
            return jsonify("No Content"), 204


