from flask import Flask
from flask_cors import CORS
from flasgger import Swagger


def create_app():
    app = Flask(__name__)
    CORS(app)
    register_routes(app)
    Swagger(app)
    return app


def register_routes(app):

    # Routes
    from app.routes.sport import sport_route
    from app.routes.relationships import relationships_route
    from app.routes.team import team_route
    from app.routes.exercise import exercise_route
    from app.routes.athlete import athlete_route
    from app.routes.championship import championship_route
    from app.routes.trends import trends_route
    from app.routes.analytics import analytics_rout
    from app.routes.chatbot import chatbot_route
    from app.routes.login import login_route

    blueprints = [
        sport_route,
        relationships_route,
        team_route,
        exercise_route,
        athlete_route,
        championship_route,
        trends_route,
        analytics_rout,
        chatbot_route,
        login_route,
    ]

    for route in blueprints:
        app.register_blueprint(route)

app = create_app()

if __name__ == "__main__":
    app.run(debug=True)
