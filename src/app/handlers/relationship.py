from flask import jsonify
from app.dao.RelationshipDAO import RelationshipDAO
from app.dao.ExerciseDAO import ExerciseDAO
from app.dao.SportDAO import SportDAO

class RelationshipHandler:
    def __init__(self):
        self.dao = RelationshipDAO(False) # True = local container testing
        self.exercise_dao = ExerciseDAO(False)
        self.sports_dao = SportDAO(False)

    
    # ==================Sport-Exercises Relationship====================================
    def add_exercise_sport(self, exercise_id, sport_id):
        if exercise_id is None or sport_id is None:
            return jsonify({"error": "Missing parameters. Both exercise_id and sport_id are required"}), 400
            
        if not self.dao.exercise_exists(exercise_id):
            cursor = self.dao.connection.cursor()
            cursor.execute("SELECT id, name FROM exercises")
            results = cursor.fetchall()
            cursor.close()
            print(f"Available exercises: {results}")
            return jsonify({"error": f"Exercise with ID {exercise_id} not found"}), 404
        
        if not self.dao.sport_exists(sport_id):
            cursor = self.dao.connection.cursor()
            cursor.execute("SELECT id, name FROM sports")
            results = cursor.fetchall()
            cursor.close()
            print(f"Available sports: {results}")
            return jsonify({"error": f"Sport with ID {sport_id} not found"}), 404


        exists = self.dao.exercise_sport_exists(exercise_id, sport_id)
        if exists:
            cursor = self.dao.connection.cursor()
            cursor.execute("SELECT exercise, sport FROM sport_exercises")
            results = cursor.fetchall()
            cursor.close()
            print(f"Existing relationships: {results}")
            return jsonify({"error": "This relationship already exists"}), 409

        if self.dao.add_exercise_sport(exercise_id, sport_id):
            return jsonify({
                "exercise_id": exercise_id,
                "sport_id": sport_id
            }), 201
        else:
            return jsonify({"error": "Failed to add relationship"}), 500

    def remove_exercise_sport(self, exercise_id, sport_id):
        if exercise_id is None or sport_id is None:
            return jsonify({"error": "Missing parameters. Both exercise_id and sport_id are required"}), 400
        
        exists = self.dao.exercise_sport_exists(exercise_id, sport_id)
        if not exists:
            cursor = self.dao.connection.cursor()

            cursor.execute("SELECT exercise, sport FROM sport_exercises LIMIT 20")

            result = cursor.fetchall()
            
            cursor.execute("SELECT exercise, sport FROM sport_exercises WHERE exercise = %s OR sport = %s", 
                        (exercise_id, sport_id))
            
            related_results = cursor.fetchall()
            
            cursor.close()

            print(f"Relationships found: {result}")

            print(f"Related relationships for exercise {exercise_id} or sport {sport_id}: {related_results}")
            
            return jsonify({"error": "This exercise-sport relationship does not exist"}), 404
        
        if self.dao.remove_exercise_sport(exercise_id, sport_id):
            return "", 204
        else:
            return jsonify({"error": "Failed to delete relationship"}), 500
    
    # ==================Exercise-Instructions Relationship====================================
    def add_exercise_instruction(self, exercise_id, json_data):
        if exercise_id is None or not json_data or 'description' not in json_data:
            return jsonify({"error": "Missing parameters. Exercise ID and description are required"}), 400
        
        description = json_data['description']
        instruction_number = json_data.get('instruction_number')  

        if not self.dao.exercise_exists(exercise_id):
            cursor = self.dao.connection.cursor()
            cursor.execute("SELECT id, name FROM exercises")
            results = cursor.fetchall()
            cursor.close()
            print(f"Available exercises: {results}")
            return jsonify({"error": f"Exercise with ID {exercise_id} not found"}), 404
        
        instruction_id = self.dao.add_exercise_instruction(exercise_id, description, instruction_number)
        if instruction_id:
            return jsonify({
                "instruction_id": instruction_id,
                "exercise_id": exercise_id,
                "instruction_number": instruction_number,
                "description": description
            }), 201
        else:
            return jsonify({"error": "Failed to add instruction"}), 500

    def remove_exercise_instruction(self, exercise_id, instruction_id):
        if instruction_id is None or exercise_id is None:
            return jsonify({"error": "Missing parameters. Both exercise_id and instruction_id are required"}), 400
        
        cursor = self.dao.connection.cursor()

        cursor.execute("SELECT id, exercise_id FROM exercise_instructions WHERE id = %s AND exercise_id = %s", 
                    (instruction_id, exercise_id))
        
        result = cursor.fetchone()

        cursor.close()
        
        if not result:
            cursor = self.dao.connection.cursor()
            cursor.execute("SELECT id, exercise_id, instruction FROM exercise_instructions WHERE exercise_id = %s", (exercise_id,))
            instructions = cursor.fetchall()
            cursor.close()
            print(f"Instructions for exercise {exercise_id}: {instructions}")
            return jsonify({"error": f"Instruction with ID {instruction_id} not found for exercise {exercise_id}"}), 404
            
        if self.dao.remove_exercise_instruction(instruction_id):
            return "", 204
        else:
            return jsonify({"error": "Failed to remove instruction"}), 500

    # ==================Exercise-Image Relationships====================================
    def add_exercise_image(self, exercise_id, json_data):
        if exercise_id is None or not json_data or 'path' not in json_data:
            return jsonify({"error": "Missing parameters. Exercise ID and image path are required"}), 400
        
        path = json_data['path']
        
        if not self.dao.exercise_exists(exercise_id):
            cursor = self.dao.connection.cursor()
            cursor.execute("SELECT id, name FROM exercises")
            results = cursor.fetchall()
            cursor.close()
            print(f"Available exercises: {results}")
            return jsonify({"error": f"Exercise with ID {exercise_id} not found"}), 404
        
        image_id = self.dao.add_exercise_image(exercise_id, path)
        if image_id:
            return jsonify({
                "image_id": image_id,
                "exercise_id": exercise_id,
                "path": path
            }), 201
        else:
            return jsonify({"error": "Failed to add image"}), 500

    def remove_exercise_image(self, exercise_id, image_id):
        if exercise_id is None or image_id is None:
            return jsonify({"error": "Missing parameters. Both exercise_id and image_id are required"}), 400
        

        cursor = self.dao.connection.cursor()
        cursor.execute("SELECT id, exercise_id FROM exercise_images WHERE id = %s AND exercise_id = %s", 
                    (image_id, exercise_id))
        result = cursor.fetchone()
        cursor.close()
        
        if not result:
            cursor = self.dao.connection.cursor()
            cursor.execute("SELECT id, exercise_id, image_path FROM exercise_images WHERE exercise_id = %s", (exercise_id,))
            images = cursor.fetchall()
            cursor.close()
            print(f"Images for exercise {exercise_id}: {images}")
            return jsonify({"error": f"Image with ID {image_id} not found for exercise {exercise_id}"}), 404
        
        if self.dao.remove_exercise_image(image_id):
            return "", 204
        else:
            return jsonify({"error": "Failed to remove image"}), 500

    # ==================Exercise-Primary Muscles Relationship====================================
    def add_exercise_primary_muscle(self, exercise_id, json_data):
        if exercise_id is None or not json_data or 'muscle_description' not in json_data:
            return jsonify({"error": "Missing parameters. Exercise ID and muscle_description are required"}), 400
        
        muscle_description = json_data['muscle_description']

        if not self.dao.exercise_exists(exercise_id):
            cursor = self.dao.connection.cursor()
            cursor.execute("SELECT id, name FROM exercises")
            results = cursor.fetchall()
            cursor.close()
            print(f"Available exercises: {results}")
            return jsonify({"error": f"Exercise with ID {exercise_id} not found"}), 404
        
        muscle_id = self.dao.add_exercise_primary_muscle(exercise_id, muscle_description)
        if muscle_id:
            return jsonify({
                "exercise_id": exercise_id,
                "muscle_id": muscle_id,
                "muscle_description": muscle_description
            }), 201
        else:
            return jsonify({"error": "Failed to add primary muscle"}), 500

    def remove_exercise_primary_muscle(self, exercise_id, muscle_id):
        if exercise_id is None or muscle_id is None:
            return jsonify({"error": "Missing parameters. Both exercise_id and muscle_id are required"}), 400
        
        cursor = self.dao.connection.cursor()
        cursor.execute("SELECT id, exercise_id FROM exercise_primary_muscles WHERE id = %s AND exercise_id = %s", 
                    (muscle_id, exercise_id))
        result = cursor.fetchone()
        cursor.close()
        
        if not result:
            cursor = self.dao.connection.cursor()
            cursor.execute("SELECT id, exercise_id, muscle FROM exercise_primary_muscles WHERE exercise_id = %s", (exercise_id,))
            muscles = cursor.fetchall()
            cursor.close()
            print(f"Primary muscles for exercise {exercise_id}: {muscles}")
            return jsonify({"error": f"Primary muscle with ID {muscle_id} not found for exercise {exercise_id}"}), 404
        
        if self.dao.remove_exercise_primary_muscle(muscle_id):
            return "", 204
        else:
            return jsonify({"error": "Failed to remove primary muscle"}), 500

    # ==================Exercise-Secondary Muscles Relationship====================================
    def add_exercise_secondary_muscle(self, exercise_id, json_data):
        if exercise_id is None or not json_data or 'muscle_description' not in json_data:
            return jsonify({"error": "Missing parameters. Exercise ID and muscle_description are required"}), 400
        
        muscle_description = json_data['muscle_description']
        
        if not self.dao.exercise_exists(exercise_id):
            cursor = self.dao.connection.cursor()
            cursor.execute("SELECT id, name FROM exercises")
            results = cursor.fetchall()
            cursor.close()
            print(f"Available exercises: {results}")
            return jsonify({"error": f"Exercise with ID {exercise_id} not found"}), 404
        
        muscle_id = self.dao.add_exercise_secondary_muscle(exercise_id, muscle_description)
        if muscle_id:
            return jsonify({
                "exercise_id": exercise_id,
                "muscle_id": muscle_id,
                "message": muscle_description
            }), 201
        else:
            return jsonify({"error": "Failed to add secondary muscle"}), 500

    def remove_exercise_secondary_muscle(self, exercise_id, muscle_id):
        if exercise_id is None or muscle_id is None:
            return jsonify({"error": "Missing parameters. Both exercise_id and muscle_id are required"}), 400
        
        cursor = self.dao.connection.cursor()
        cursor.execute("SELECT id, exercise_id FROM exercise_secondary_muscles WHERE id = %s AND exercise_id = %s", 
                    (muscle_id, exercise_id))
        result = cursor.fetchone()
        cursor.close()
        
        if not result:
            cursor = self.dao.connection.cursor()
            cursor.execute("SELECT id, exercise_id, muscle FROM exercise_secondary_muscles WHERE exercise_id = %s", (exercise_id,))
            muscles = cursor.fetchall()
            cursor.close()
            print(f"Secondary muscles for exercise {exercise_id}: {muscles}")
            return jsonify({"error": f"Secondary muscle with ID {muscle_id} not found for exercise {exercise_id}"}), 404
        
        if self.dao.remove_exercise_secondary_muscle(muscle_id):
            return "", 204
        else:
            return jsonify({"error": "Failed to remove secondary muscle"}), 500