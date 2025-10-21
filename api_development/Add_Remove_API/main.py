from flask import Flask, request
from flask_cors import CORS

from handler.relationship import RelationshipHandler

app = Flask(__name__)
CORS(app)

# Exercise-Sports relationships
@app.route('/exercise/<int:exercise_id>/sport/<int:sport_id>', methods=['POST', 'DELETE'])
def exercise_sport_relationship(exercise_id, sport_id):
    handler = RelationshipHandler()
    
    if request.method == 'POST':
        return handler.add_exercise_sport(exercise_id, sport_id)
    elif request.method == 'DELETE':
        return handler.remove_exercise_sport(exercise_id, sport_id)

# Exercise-Instructions relationships
@app.route('/exercise/<int:exercise_id>/instruction', methods=['POST'])
def add_exercise_instruction(exercise_id):
    return RelationshipHandler().add_exercise_instruction(exercise_id, request.json)

@app.route('/exercise/<int:exercise_id>/instruction/<int:instruction_id>', methods=['DELETE'])
def remove_exercise_instruction(exercise_id, instruction_id):
    return RelationshipHandler().remove_exercise_instruction(instruction_id)


# Exercise-Primary Muscles relationships
@app.route('/exercise/<int:exercise_id>/primary-muscle', methods=['POST'])
def add_exercise_primary_muscle(exercise_id):
    return RelationshipHandler().add_exercise_primary_muscle(exercise_id, request.json)

@app.route('/exercise/<int:exercise_id>/primary-muscle/<int:muscle_id>', methods=['DELETE'])
def remove_exercise_primary_muscle(exercise_id, muscle_id):
    return RelationshipHandler().remove_exercise_primary_muscle(exercise_id, muscle_id)

# Exercise-Secondary Muscles relationships
@app.route('/exercise/<int:exercise_id>/secondary-muscle', methods=['POST'])
def add_exercise_secondary_muscle(exercise_id):
    return RelationshipHandler().add_exercise_secondary_muscle(exercise_id, request.json)

@app.route('/exercise/<int:exercise_id>/secondary-muscle/<int:muscle_id>', methods=['DELETE'])
def remove_exercise_secondary_muscle(exercise_id, muscle_id):
    return RelationshipHandler().remove_exercise_secondary_muscle(exercise_id, muscle_id)

# Exercise-Images relationships
@app.route('/exercise/<int:exercise_id>/image', methods=['POST'])
def add_exercise_image(exercise_id):
    return RelationshipHandler().add_exercise_image(exercise_id, request.json)

@app.route('/exercise/<int:exercise_id>/image/<int:image_id>', methods=['DELETE'])
def remove_exercise_image(exercise_id, image_id):
    return RelationshipHandler().remove_exercise_image(exercise_id, image_id)


if __name__ == '__main__':
    app.run(debug=True)