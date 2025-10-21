from flask import jsonify
# from api_development.CRUD_API.DAO.ExerciseDAO import ExerciseDAO

from DAO.ExerciseDAO import ExerciseDAO
class ExerciseHandler():
    def exercise_to_dict(self, exercise, instructions, images, primary_muscles, secondary_muscles):
        result = {}
        result['id'] = exercise[0]
        result['alter_id'] = exercise[1]
        result['name'] = exercise[2]
        result['force'] = exercise[3]
        result['level'] = exercise[4]
        result['mechanic'] = exercise[5]
        result['equipment'] = exercise[6]
        result['category'] = exercise[7]
        if instructions:
            result['instructions'] = instructions
        if images:
            result['images'] = images
        if primary_muscles:
            result['primary_muscles'] = primary_muscles
        if secondary_muscles:
            result['secondary_muscles'] = secondary_muscles
        return result

    def instructions_to_dict(self, instructions):
        result = {}
        result['instruction_id'] = instructions[0]
        result['instruction_number'] = instructions[1]
        result['description'] = instructions[2]
        return result

    def images_to_dict(self, images):
        result = {}
        result['image_id'] = images[0]
        result['path'] = images[1]
        return result

    def primary_muscle_to_dict(self, primary_muscles):
        result = {}
        result['muscle_id'] = primary_muscles[0]
        result['name'] = primary_muscles[1]
        return result

    def secondary_muscle_to_dict(self, secondary_muscles):
        result = {}
        result['muscle_id'] = secondary_muscles[0]
        result['name'] = secondary_muscles[1]
        return result

    def get_all_exercises(self):
        dao = ExerciseDAO(False)

        exercises = dao.get_all_exercises()

        result_exercises = []

        for exercise in exercises:
            obj = self.exercise_to_dict(exercise, None, None, None, None)
            result_exercises.append(obj)

        return jsonify(result_exercises), 200

    def get_exercise_by_id(self, id):
        dao = ExerciseDAO(False)

        exercise = dao.get_exercise_by_id(id)

        if not exercise:
            return jsonify("Invalid ID. Record not found."), 404

        instructions = dao.get_instructions_by_exercise(id)
        result_instructions = []

        for instruction in instructions:
            obj = self.instructions_to_dict(instruction)
            result_instructions.append(obj)

        images = dao.get_images_by_exercise(id)
        result_images = []

        for image in images:
            obj = self.images_to_dict(image)
            result_images.append(obj)

        primary_muscles = dao.get_primary_muscles_by_exercise(id)
        result_primary_muscles = []

        for primary_muscle in primary_muscles:
            obj = self.primary_muscle_to_dict(primary_muscle)
            result_primary_muscles.append(obj)

        secondary_muscles = dao.get_secondary_muscles_by_exercise(id)
        result_secondary_muscles = []

        for secondary_muscle in secondary_muscles:
            obj = self.secondary_muscle_to_dict(secondary_muscle)
            result_secondary_muscles.append(obj)

        result_exercise = self.exercise_to_dict(exercise, result_instructions, result_images, result_primary_muscles, result_secondary_muscles)

        print(result_exercise)

        return jsonify(result_exercise), 200

    def create_exercise(self, json):
        try:
            alter_id = json['alter_id']
            category = json['category']
            equipment = json['equipment']
            force = json['force']
            level = json['level']
            mechanic = json['mechanic']
            name = json['name']

        except KeyError:
            print(json)
            return jsonify("Missing parameters in request"), 400

        dao = ExerciseDAO(False)

        pid = dao.create_exercise(alter_id, category, equipment, force, level, mechanic, name)
        if not pid:
            return jsonify("Server Error"), 500
        else:
            json['id'] = pid
            return jsonify(json), 201

    def update_exercise_by_id(self, id, json):
        try:
            alter_id = json['alter_id']
            category = json['category']
            equipment = json['equipment']
            force = json['force']
            level = json['level']
            mechanic = json['mechanic']
            name = json['name']

        except KeyError:
            return jsonify("Missing parameters in request"), 400

        dao = ExerciseDAO(False)

        pid = dao.update_exercise_by_id(id, alter_id, category, equipment, force, level, mechanic, name)

        if not pid:
            return jsonify("Server Error"), 500
        else:
            json['id'] = pid
            return jsonify(json), 200


    def delete_exercise_by_id(self, id):
        dao = ExerciseDAO(False)

        deleted_exercise = dao.delete_exercise_by_id(id)

        if not deleted_exercise:
            return jsonify("Invalid ID. Record not found."), 404
        else:
            return jsonify("No Content"), 204


