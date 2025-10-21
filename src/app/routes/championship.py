from flask import request, Blueprint
from app.handlers.championship import ChampionshipHandler

championship_route = Blueprint('championship', __name__)

@championship_route.route('/championship', methods=['GET', 'POST'])
def championship():
    if request.method == 'GET':
        return ChampionshipHandler().get_all_championships()
    elif request.method == 'POST':
        return ChampionshipHandler().create_championship(request.json)

@championship_route.route('/championship/<int:id>', methods=['GET', 'PUT', 'DELETE'])
def championship_by_id(id):
    if request.method == 'GET':
        return ChampionshipHandler().get_championship_by_id(id)
    elif request.method == 'PUT':
        return ChampionshipHandler().update_championship_by_id(id, request.json)
    elif request.method == 'DELETE':
        return ChampionshipHandler().delete_championship_by_id(id)