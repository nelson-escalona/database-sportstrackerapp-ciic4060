from flask import jsonify
from app.dao.ExerciseTrendsDAO import ExerciseTrendsDAO

class ExerciseTrendsHandler():
    def map_exercise_trend(self, record):
        return {
            "exercise_id": record[0],
            "name": record[1],
            "sports_related": record[2]
        }

    def map_exercise_muscle(self, record):
        return {
            "exercise_id": record[0],
            "name": record[1]
        }

    def map_complex_exercise(self, record):
        return {
            "exercise_id": record[0],
            "name": record[1],
            "muscle_groups": record[2]
        }

    def get_most_performed_exercises(self):
        dao = ExerciseTrendsDAO(False)
        exercises = dao.get_most_performed_exercises()
        print("Exercises fetched:", exercises)
        result = [self.map_exercise_trend(e) for e in exercises]
        return jsonify(result), 200

    def get_exercises_by_muscle_group(self, muscle):
        dao = ExerciseTrendsDAO(False)
        exercises = dao.get_exercises_by_muscle_group(muscle)

        if not exercises:
            return jsonify({"error": "No exercises found for this muscle group."}), 404

        result = [self.map_exercise_muscle(e) for e in exercises]
        return jsonify(result), 200

    def get_most_complex_exercises(self):
        dao = ExerciseTrendsDAO(False)
        exercises = dao.get_most_complex_exercises()

        result = [self.map_complex_exercise(e) for e in exercises]
        return jsonify(result), 200