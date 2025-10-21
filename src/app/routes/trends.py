from flask import request, jsonify, Blueprint
from flask_cors import CORS

from app.handlers.exercise_trends import ExerciseTrendsHandler

trends_route = Blueprint("exercise_trends",__name__)
CORS(trends_route)

exercise_handler = ExerciseTrendsHandler()

# Endpoint: GET /exercises/most-performed
# Description: Retrieves top 5 exercises performed most frequently.
@trends_route.route('/exercises/most-performed', methods=['GET'])
def most_performed_exercises():
    return exercise_handler.get_most_performed_exercises()

# Endpoint: GET /exercises/muscle-group?muscle={muscle_text}
# Description: Retrieves exercises that target a specific muscle.
@trends_route.route('/exercises/muscle-group', methods=['GET'])
def exercises_by_muscle():
    muscle = request.args.get('muscle')
    if not muscle:
        return jsonify({"error": "Missing 'muscle' query parameter."}), 400
    return exercise_handler.get_exercises_by_muscle_group(muscle)

# Endpoint: GET /exercises/most-complex
# Description: Retrieves exercises that engage the most different muscle groups.
# Only the exercises with the most number of muscles involved must be retrieved .
@trends_route.route('/exercises/most-complex', methods=['GET'])
def most_complex_exercises():
    return exercise_handler.get_most_complex_exercises()

if __name__ == '__main__':
    trends_route.run(debug=True)