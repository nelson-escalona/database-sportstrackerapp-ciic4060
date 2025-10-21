from flask import Blueprint

from app.handlers.team import TeamHandler
from app.handlers.championship import ChampionshipHandler
from app.handlers.sport import SportsHandler

# from handlers.players import players
analytics_rout = Blueprint("analytics", __name__)


# Teams
@analytics_rout.route("/teams/top-teams", methods=["GET"])
def top_three_teams():
    return TeamHandler().get_top_teams()


@analytics_rout.route("/teams/sports-distribution", methods=["GET"])
def sport_distribution():
    return TeamHandler().get_sport_distribution()


# Sports
@analytics_rout.route("/sports/popularity", methods=["GET"])
def sport_popularity():
    return SportsHandler().get_sport_popularity()


# Championships
@analytics_rout.route("/championships/most-wins", methods=["GET"])
def sport_most_wins():
    return ChampionshipHandler().get_most_wins()
