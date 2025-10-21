from flask import request, Blueprint
from app.handlers.exercise import ExerciseHandler

exercise_route = Blueprint('exercise', __name__)


@exercise_route.route('/exercise', methods=['GET', 'POST'])
def exercise():
    if request.method == 'GET':
        return ExerciseHandler().get_all_exercises()
    elif request.method == 'POST':
        return ExerciseHandler().create_exercise(request.json)

@exercise_route.route('/exercise/<int:id>', methods=['GET', 'PUT', 'DELETE'])
def exercise_by_id(id):
    if request.method == 'GET':
        return ExerciseHandler().get_exercise_by_id(id)
    elif request.method == 'PUT':
        return ExerciseHandler().update_exercise_by_id(id, request.json)
    elif request.method == 'DELETE':
        return ExerciseHandler().delete_exercise_by_id(id)