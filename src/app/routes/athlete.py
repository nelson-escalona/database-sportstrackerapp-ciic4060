from flask import request, Blueprint
from app.handlers.athlete import AthletesHandler

athlete_route = Blueprint('athlete', __name__)

@athlete_route.route('/athlete', methods=['GET', 'POST'])
def athlete():
    if request.method == 'GET':
        return AthletesHandler().get_all_athletes()
    elif request.method == 'POST':
        return AthletesHandler().create_athlete(request.json)

@athlete_route.route('/athlete/<int:id>', methods=['GET', 'PUT', 'DELETE'])
def athlete_by_id(id):
    if request.method == 'GET':
        return AthletesHandler().get_athlete_by_id(id)
    elif request.method == 'PUT':
        return AthletesHandler().update_athlete_by_id(id, request.json)
    elif request.method == 'DELETE':
        return AthletesHandler().delete_athlete_by_id(id)