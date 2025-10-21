from flask import jsonify
from app.dao.TeamDAO import TeamDAO


class TeamHandler:
    def map_to_dict(self, team):
        result = {}
        result["id"] = team[0]
        result["name"] = team[1]
        result["sport_id"] = team[2]
        return result

    def get_all_teams(self):
        dao = TeamDAO(False)

        teams = dao.get_all_teams()

        result_teams = []

        for team in teams:
            obj = self.map_to_dict(team)
            result_teams.append(obj)

        return jsonify(result_teams), 200

    def get_team_by_id(self, id):
        dao = TeamDAO(False)

        team = dao.get_team_by_id(id)

        if not team:
            return jsonify("Invalid ID. Record not found."), 404
        else:
            result_team = self.map_to_dict(team)

            return jsonify(result_team), 200

    def create_team(self, json):
        try:
            name = json["name"]
            sport_id = json["sport_id"]
        except KeyError:
            return jsonify("Missing parameters in request"), 400

        dao = TeamDAO(False)

        pid = dao.create_team(name, sport_id)
        if not pid:
            return jsonify("Server Error"), 500
        else:
            json["id"] = pid
            return jsonify(json), 201

    def update_team_by_id(self, id, json):
        try:
            name = json["name"]
            sport_id = json["sport_id"]
        except KeyError:
            return jsonify("Missing parameters in request"), 400

        dao = TeamDAO(False)

        pid = dao.update_team_by_id(id, name, sport_id)

        if not pid:
            return jsonify("Server Error"), 500
        else:
            json["id"] = pid
            return jsonify(json), 200

    def delete_team_by_id(self, id):
        dao = TeamDAO(False)

        deleted_team_id = dao.delete_team_by_id(id)

        if not deleted_team_id:
            return jsonify("Invalid ID. Record not found."), 404
        else:
            return jsonify("No Content"), 204

    def map_to_top_teams(self, team):
        result = {}
        result["team_id"] = team[0]
        result["name"] = team[1]
        result["sport"] = team[2]
        result["championships_won"] = team[3]
        return result

    def map_to_sport_distribution(self, team):
        result = {}
        result["sport"] = team[0]
        result["team_count"] = team[1]
        return result

    def get_top_teams(self):
        dao = TeamDAO(False)

        teams = dao.get_top_teams()

        result_teams = []

        for team in teams:
            obj = self.map_to_top_teams(team)
            result_teams.append(obj)

        return jsonify(result_teams), 200

    def get_sport_distribution(self):
        dao = TeamDAO(False)

        teams = dao.get_sport_distribution()

        result_teams = []

        for team in teams:
            obj = self.map_to_sport_distribution(team)
            result_teams.append(obj)

        return jsonify(result_teams), 200
