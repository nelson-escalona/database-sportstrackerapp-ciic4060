from flask import jsonify

from DAO.sportsDAO import SportDAO


# from DAO.playerDAO import playerDAO
class sports:
    def map_to_sport_popularity(self, team):
        result = {}
        result["sport"] = team[0]
        result["athlete_count"] = team[1]
        return result

    def get_sport_popularity(self):
        dao = SportDAO(True)

        teams = dao.get_sport_popularity()

        result_teams = []

        for team in teams:
            obj = self.map_to_sport_popularity(team)
            result_teams.append(obj)

        return jsonify(result_teams), 200
