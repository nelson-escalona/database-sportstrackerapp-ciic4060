from flask import request, Blueprint
from app.handlers.team import TeamHandler

team_route = Blueprint("team", __name__)


@team_route.route("/team", methods=["GET", "POST"])
def team():
    if request.method == "GET":
        return TeamHandler().get_all_teams()
    elif request.method == "POST":
        return TeamHandler().create_team(request.json)


@team_route.route("/team/<int:id>", methods=["GET", "PUT", "DELETE"])
def team_by_id(id):
    if request.method == "GET":
        return TeamHandler().get_team_by_id(id)
    elif request.method == "PUT":
        return TeamHandler().update_team_by_id(id, request.json)
    elif request.method == "DELETE":
        return TeamHandler().delete_team_by_id(id)
