from flask import jsonify
from app.dao.ChampionshipDAO import ChampionshipDAO
from app.dao.TeamDAO import TeamDAO

from app.handlers.team import TeamHandler


class ChampionshipHandler:
    def map_to_dict(self, championship):
        result = {}
        result["id"] = championship[0]
        result["name"] = championship[1]
        result["winner_team_id"] = championship[2]
        result["year"] = championship[3]
        return result

    def get_all_championships(self):
        dao = ChampionshipDAO(False)

        championships = dao.get_all_championships()

        result_championships = []

        for championship in championships:
            obj = self.map_to_dict(championship)
            result_championships.append(obj)

        return jsonify(result_championships), 200

    def get_championship_by_id(self, id):
        dao = ChampionshipDAO(False)

        championship = dao.get_championship_by_id(id)

        if not championship:
            return jsonify("Invalid ID. Record not found."), 404

        result_championship = self.map_to_dict(championship)

        winner_team = TeamDAO(False).get_team_by_id(
            result_championship["winner_team_id"]
        )
        result_winner_team = TeamHandler().map_to_dict(winner_team)
        del result_winner_team["sport_id"]
        result_winner_team["team_id"] = result_winner_team.pop("id")

        del result_championship["winner_team_id"]
        result_championship["winner_team"] = result_winner_team

        return jsonify(result_championship), 200

    def create_championship(self, json):
        try:
            name = json["name"]
            year = json["year"]
            winner_team_id = json["winner_team_id"]
        except KeyError:
            return jsonify("Missing parameters in request"), 400

        dao = ChampionshipDAO(False)

        pid = dao.create_championship(name, year, winner_team_id)
        if not pid:
            return jsonify("Server Error"), 500
        else:
            json["id"] = pid
            return jsonify(json), 201

    def update_championship_by_id(self, id, json):
        try:
            name = json["name"]
            year = json["year"]
            winner_team_id = json["winner_team_id"]
        except KeyError:
            return jsonify("Missing parameters in request"), 400

        dao = ChampionshipDAO(False)

        pid = dao.update_championship_by_id(id, name, year, winner_team_id)

        if not pid:
            return jsonify("Server Error"), 500
        else:
            json["id"] = pid
            return jsonify(json), 200

    def delete_championship_by_id(self, id):
        dao = ChampionshipDAO(False)

        deleted_championship_id = dao.delete_championship_by_id(id)

        if not deleted_championship_id:
            return jsonify("Invalid ID. Record not found."), 404
        else:
            return jsonify("No Content"), 204

    def map_to_top_most_wins(self, team):
        result = {}
        result["team_id"] = team[0]
        result["name"] = team[1]
        result["total_wins"] = team[2]
        return result

    def get_most_wins(self):
        dao = ChampionshipDAO(False)

        teams = dao.get_most_wins()

        result_teams = []

        for team in teams:
            obj = self.map_to_top_most_wins(team)
            result_teams.append(obj)

        return jsonify(result_teams), 200
