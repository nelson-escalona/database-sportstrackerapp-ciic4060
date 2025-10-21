from flask import request, Blueprint
from app.handlers.sport import SportsHandler

sport_route = Blueprint('sport', __name__)


@sport_route.route('/sport', methods=['GET', 'POST'])
def sport():
    if request.method == 'GET':
        return SportsHandler().get_all_sports()
    elif request.method == 'POST':
        return SportsHandler().create_sport(request.json)

@sport_route.route('/sport/<int:id>', methods=['GET', 'PUT', 'DELETE'])
def sport_by_id(id):
    if request.method == 'GET':
        return SportsHandler().get_sport_by_id(id)
    elif request.method == 'PUT':
        return SportsHandler().update_sport_by_id(id, request.json)
    elif request.method == 'DELETE':
        return SportsHandler().delete_sport_by_id(id)