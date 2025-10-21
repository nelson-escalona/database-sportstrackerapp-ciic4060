from app.db import get_db_connection

class ExerciseDAO():
    def __init__(self, local):
        try: 
            self.connection = get_db_connection(local)
        except Exception as e:
            print(f"Error connecting to db: {e}")
            raise

    def get_all_exercises(self):
        cursor = self.connection.cursor()
        query = "SELECT * FROM exercises;"
        cursor.execute(query)
        result = []
        for row in cursor:
            result.append(row)
        cursor.close()
        return result

    def get_exercise_by_id(self, id):
        cursor = self.connection.cursor()
        query = "SELECT * FROM exercises WHERE id = %s;"
        cursor.execute(query, (id,))
        result = cursor.fetchone()
        cursor.close()
        return result

    def get_instructions_by_exercise(self, id):
        cursor = self.connection.cursor()
        query = "SELECT id as instruction_id, instruction_number, instruction as description FROM exercise_instructions WHERE exercise_id = 1;"
        cursor.execute(query, (id,))
        result = cursor.fetchall()
        cursor.close()
        return result

    def get_images_by_exercise(self, id):
        cursor = self.connection.cursor()
        query = "SELECT id, image_path FROM exercise_images WHERE exercise_id = %s;"
        cursor.execute(query, (id,))
        result = cursor.fetchall()
        cursor.close()
        return result

    def get_primary_muscles_by_exercise(self, id):
        cursor = self.connection.cursor()
        query = "SELECT id, muscle FROM exercise_primary_muscles WHERE exercise_id = 1;"
        cursor.execute(query, (id,))
        result = cursor.fetchall()
        cursor.close()
        return result

    def get_secondary_muscles_by_exercise(self, id):
        cursor = self.connection.cursor()
        query = "SELECT id, muscle FROM exercise_secondary_muscles WHERE exercise_id = 1;"
        cursor.execute(query, (id,))
        result = cursor.fetchall()
        cursor.close()
        return result

    def create_exercise(self, alter_id, category, equipment, force, level, mechanic, name):
        cursor = self.connection.cursor()
        query = "INSERT INTO exercises (id, alter_id, category, equipment, force, level, mechanic, name) VALUES ((SELECT (MAX(id)+1) FROM exercises), %s, %s, %s, %s, %s, %s, %s) RETURNING id;"
        cursor.execute(query, (alter_id, category, equipment, force, level, mechanic, name))
        pid = cursor.fetchone()[0]
        self.connection.commit()
        cursor.close()
        return pid

    def update_exercise_by_id(self, id, alter_id, category, equipment, force, level, mechanic, name):
        cursor = self.connection.cursor()
        query = "UPDATE exercises SET alter_id = %s, category = %s, equipment = %s, force = %s, level = %s, mechanic = %s, name = %s WHERE id = %s RETURNING id;"
        cursor.execute(query, (alter_id, category, equipment, force, level, mechanic, name, id))
        pid = cursor.fetchone()[0]
        self.connection.commit()
        cursor.close()
        return pid

    def delete_exercise_by_id(self, id):
        cursor = self.connection.cursor()
        query = "DELETE FROM exercises WHERE id = %s;"
        cursor.execute(query, (id,))
        self.connection.commit()
        cursor.close()
        return id
