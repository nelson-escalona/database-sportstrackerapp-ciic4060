from flask import Flask, request, jsonify
from flask_cors import CORS

from handler.athlete import AthletesHandler
from handler.sport import SportsHandler
from handler.exercise import ExerciseHandler
from handler.team import TeamHandler
from handler.championship import ChampionshipHandler

app = Flask(__name__)
CORS(app)

@app.route('/athlete', methods=['GET', 'POST'])
def athlete():
    if request.method == 'GET':
        return AthletesHandler().get_all_athletes()
    elif request.method == 'POST':
        return AthletesHandler().create_athlete(request.json)

@app.route('/athlete/<int:id>', methods=['GET', 'PUT', 'DELETE'])
def athlete_by_id(id):
    if request.method == 'GET':
        return AthletesHandler().get_athlete_by_id(id)
    elif request.method == 'PUT':
        return AthletesHandler().update_athlete_by_id(id, request.json)
    elif request.method == 'DELETE':
        return AthletesHandler().delete_athlete_by_id(id)

@app.route('/sport', methods=['GET', 'POST'])
def sport():
    if request.method == 'GET':
        return SportsHandler().get_all_sports()
    elif request.method == 'POST':
        return SportsHandler().create_sport(request.json)

@app.route('/sport/<int:id>', methods=['GET', 'PUT', 'DELETE'])
def sport_by_id(id):
    if request.method == 'GET':
        return SportsHandler().get_sport_by_id(id)
    elif request.method == 'PUT':
        return SportsHandler().update_sport_by_id(id, request.json)
    elif request.method == 'DELETE':
        return SportsHandler().delete_sport_by_id(id)

@app.route('/exercise', methods=['GET', 'POST'])
def exercise():
    if request.method == 'GET':
        return ExerciseHandler().get_all_exercises()
    elif request.method == 'POST':
        return ExerciseHandler().create_exercise(request.json)

@app.route('/exercise/<int:id>', methods=['GET', 'PUT', 'DELETE'])
def exercise_by_id(id):
    if request.method == 'GET':
        return ExerciseHandler().get_exercise_by_id(id)
    elif request.method == 'PUT':
        return ExerciseHandler().update_exercise_by_id(id, request.json)
    elif request.method == 'DELETE':
        return ExerciseHandler().delete_exercise_by_id(id)

@app.route('/team', methods=['GET', 'POST'])
def team():
    if request.method == 'GET':
        return TeamHandler().get_all_teams()
    elif request.method == 'POST':
        return TeamHandler().create_team(request.json)

@app.route('/team/<int:id>', methods=['GET', 'PUT', 'DELETE'])
def team_by_id(id):
    if request.method == 'GET':
        return TeamHandler().get_team_by_id(id)
    elif request.method == 'PUT':
        return TeamHandler().update_team_by_id(id, request.json)
    elif request.method == 'DELETE':
        return TeamHandler().delete_team_by_id(id)

@app.route('/championship', methods=['GET', 'POST'])
def championship():
    if request.method == 'GET':
        return ChampionshipHandler().get_all_championships()
    elif request.method == 'POST':
        return ChampionshipHandler().create_championship(request.json)

@app.route('/championship/<int:id>', methods=['GET', 'PUT', 'DELETE'])
def championship_by_id(id):
    if request.method == 'GET':
        return ChampionshipHandler().get_championship_by_id(id)
    elif request.method == 'PUT':
        return ChampionshipHandler().update_championship_by_id(id, request.json)
    elif request.method == 'DELETE':
        return ChampionshipHandler().delete_championship_by_id(id)

if __name__ == '__main__':
    app.run(debug=True)