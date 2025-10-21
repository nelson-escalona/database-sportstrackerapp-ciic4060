from flask import jsonify

from DAO.championshipDAO import ChampionDAO


# from DAO.playerDAO import playerDAO
class champions:
    def map_to_top_most_wins(self, team):
        result = {}
        result["team_id"] = team[0]
        result["name"] = team[1]
        result["total_wins"] = team[2]
        return result

    def get_most_wins(self):
        dao = ChampionDAO(True)

        teams = dao.get_most_wins()

        result_teams = []

        for team in teams:
            obj = self.map_to_top_most_wins(team)
            result_teams.append(obj)

        return jsonify(result_teams), 200
