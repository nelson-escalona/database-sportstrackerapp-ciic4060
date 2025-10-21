from flask import jsonify

from DAO.teamDAO import TeamDAO
# from DAO.playerDAO import playerDAO
class teams:
    def map_to_top_teams(self, team):
        result = {}
        result['team_id'] = team[0]
        result['name'] = team[1]
        result['sport'] = team[2]
        result['championships_won'] = team[3]
        return result
    def map_to_sport_distribution(self, team):
        result = {}
        result['sport'] = team[0]
        result['team_count'] = team[1]
        return result

    def get_top_teams(self): 
        dao = TeamDAO(True)

        teams = dao.get_top_teams()

        result_teams = []

        for team in teams:
            obj = self.map_to_top_teams(team)
            result_teams.append(obj)

        return jsonify(result_teams), 200
    
    def get_sport_distribution(self): 
        dao = TeamDAO(True)

        teams = dao.get_sport_distribution()

        result_teams = []

        for team in teams:
            obj = self.map_to_sport_distribution(team)
            result_teams.append(obj)

        return jsonify(result_teams), 200