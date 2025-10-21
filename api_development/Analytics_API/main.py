from flask import Flask
from flask_cors import CORS

from handler.teams import teams
from handler.championships import champions
from handler.sports import sports

# from handlers.players import players
app = Flask(__name__)
CORS(app)


# Teams
@app.route("/teams/top-teams", methods=["GET"])
def top_three_teams():
    return teams().get_top_teams()


@app.route("/teams/sports-distribution", methods=["GET"])
def sport_distribution():
    return teams().get_sport_distribution()


# Sports
@app.route("/sports/popularity", methods=["GET"])
def sport_popularity():
    return sports().get_sport_popularity()


# Championships
@app.route("/championships/most-wins", methods=["GET"])
def sport_most_wins():
    return champions().get_most_wins()


if __name__ == "__main__":
    app.run(debug=True, port=5003)
