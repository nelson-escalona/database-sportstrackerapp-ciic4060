import psycopg2
from configparser import ConfigParser

class RelationshipDAO:
    def __init__(self, local):
        credentials = ConfigParser()
        if local is True:
            try:
                credentials.read('credentials/local_cred.ini')
                self.connection = psycopg2.connect(host=credentials['postgresql']['host'],
                                              port=credentials['postgresql']['port'],
                                              database=credentials['postgresql']['database'],
                                              user=credentials['postgresql']['user'],
                                              password=credentials['postgresql']['password']
                                              )
            except psycopg2.Error as err:
                print("Couldn't connect successfully. See below for more information:\n")
                print(err)
        else:
            try:
                credentials.read('credentials/cloud_cred.ini')
                self.connection = psycopg2.connect(host=credentials['postgresql']['host'],
                                              port=credentials['postgresql']['port'],
                                              database=credentials['postgresql']['database'],
                                              user=credentials['postgresql']['user'],
                                              password=credentials['postgresql']['password']
                                              )
            except psycopg2.Error as err:
                print("Couldn't connect successfully. See below for more information:\n")
                print(err)


    def sport_exists(self, sport_id):
        cursor = self.connection.cursor()
        query = "SELECT 1 FROM sports WHERE id = %s"
        cursor.execute(query, (sport_id,))
        result = cursor.fetchone()
        cursor.close()
        return result is not None
    

    # ==================Sport-Exercises Relationship====================================
    def exercise_sport_exists(self, exercise_id, sport_id):
        cursor = self.connection.cursor()
        query = "SELECT 1 FROM sport_exercises WHERE exercise = %s AND sport = %s"
        cursor.execute(query, (exercise_id, sport_id))
        result = cursor.fetchone()
        cursor.close()
        return result is not None
    
    def add_exercise_sport(self, exercise_id, sport_id):
        cursor = self.connection.cursor()
        try:
            query = "INSERT INTO sport_exercises (sport, exercise) VALUES (%s, %s)"
            cursor.execute(query, (sport_id, exercise_id))
            self.connection.commit()
            return True
        except Exception as e:
            self.connection.rollback()
            return False
        finally:
            cursor.close()
    
    def remove_exercise_sport(self, exercise_id, sport_id):
        cursor = self.connection.cursor()
        try:
            query = "DELETE FROM sport_exercises WHERE sport = %s AND exercise = %s"
            cursor.execute(query, (sport_id, exercise_id))
            self.connection.commit()
            return cursor.rowcount > 0
        except Exception as e:
            self.connection.rollback()
            return False
        finally:
            cursor.close()
    
    def exercise_exists(self, exercise_id):
        cursor = self.connection.cursor()
        query = "SELECT 1 FROM exercises WHERE id = %s"
        cursor.execute(query, (exercise_id,))
        result = cursor.fetchone()
        cursor.close()
        return result is not None
    
    # ====================================Exercise-Instructions Relationship====================================
    def exercise_instruction_exists(self, exercise_id, instruction_id):
        cursor = self.connection.cursor()
        query = "SELECT 1 FROM exercise_instructions WHERE id = %s AND exercise_id = %s"
        cursor.execute(query, (instruction_id, exercise_id))
        result = cursor.fetchone()
        cursor.close()
        return result is not None
    
    def add_exercise_instruction(self, exercise_id, instruction, instruction_number=None):
        cursor = self.connection.cursor()
        try:
            # Get the next available ID
            cursor.execute("SELECT MAX(id) FROM exercise_instructions")
            max_id = cursor.fetchone()[0]
            new_id = 1 if max_id is None else max_id + 1
            
            # If instruction_number not provided, get the next number for this exercise
            if instruction_number is None:
                cursor.execute(
                    "SELECT COALESCE(MAX(instruction_number), 0) + 1 FROM exercise_instructions WHERE exercise_id = %s",
                    (exercise_id,)
                )
                instruction_number = cursor.fetchone()[0]
            
            query = """INSERT INTO exercise_instructions 
                    (id, exercise_id, instruction_number, instruction) 
                    VALUES (%s, %s, %s, %s) RETURNING id"""
            cursor.execute(query, (new_id, exercise_id, instruction_number, instruction))
            instruction_id = cursor.fetchone()[0]
            self.connection.commit()
            return instruction_id
        except Exception as e:
            print(f"Error adding exercise instruction: {e}")
            self.connection.rollback()
            return None
        finally:
            cursor.close()
    
    def remove_exercise_instruction(self, instruction_id):
        cursor = self.connection.cursor()
        try:
            query = "DELETE FROM exercise_instructions WHERE id = %s"
            cursor.execute(query, (instruction_id,))
            self.connection.commit()
            return cursor.rowcount > 0
        except Exception as e:
            print(f"Error removing exercise instruction: {e}")
            self.connection.rollback()
            return False
        finally:
            cursor.close()
    
    # ====================================Exercise-Primary Muscle Relationship====================================
    def exercise_primary_muscle_exists(self, exercise_id, muscle_id):
        cursor = self.connection.cursor()
        query = "SELECT 1 FROM exercise_primary_muscles WHERE id = %s AND exercise_id = %s"
        cursor.execute(query, (muscle_id, exercise_id))
        result = cursor.fetchone()
        cursor.close()
        return result is not None
    
    def add_exercise_primary_muscle(self, exercise_id, muscle):
        cursor = self.connection.cursor()
        try:
            # Get the next available ID
            cursor.execute("SELECT MAX(id) FROM exercise_primary_muscles")
            max_id = cursor.fetchone()[0]
            new_id = 1 if max_id is None else max_id + 1
            
            query = "INSERT INTO exercise_primary_muscles (id, exercise_id, muscle) VALUES (%s, %s, %s) RETURNING id"
            cursor.execute(query, (new_id, exercise_id, muscle))
            muscle_id = cursor.fetchone()[0]
            self.connection.commit()
            return muscle_id
        except Exception as e:
            print(f"Error adding exercise primary muscle: {e}")
            self.connection.rollback()
            return None
        finally:
            cursor.close()
    
    def remove_exercise_primary_muscle(self, muscle_id):
        cursor = self.connection.cursor()
        try:
            query = "DELETE FROM exercise_primary_muscles WHERE id = %s"
            cursor.execute(query, (muscle_id,))
            self.connection.commit()
            return cursor.rowcount > 0
        except Exception as e:
            print(f"Error removing exercise primary muscle: {e}")
            self.connection.rollback()
            return False
        finally:
            cursor.close()



    # ==================Exercise-Secondary Muscle relationships====================================
    def exercise_secondary_muscle_exists(self, exercise_id, muscle_id):
        cursor = self.connection.cursor()
        query = "SELECT 1 FROM exercise_secondary_muscles WHERE id = %s AND exercise_id = %s"
        cursor.execute(query, (muscle_id, exercise_id))
        result = cursor.fetchone()
        cursor.close()
        return result is not None
    
    def add_exercise_secondary_muscle(self, exercise_id, muscle):
        cursor = self.connection.cursor()
        try:
            # Get the next available ID
            cursor.execute("SELECT MAX(id) FROM exercise_secondary_muscles")
            max_id = cursor.fetchone()[0]
            new_id = 1 if max_id is None else max_id + 1
            
            query = "INSERT INTO exercise_secondary_muscles (id, exercise_id, muscle) VALUES (%s, %s, %s) RETURNING id"
            cursor.execute(query, (new_id, exercise_id, muscle))
            muscle_id = cursor.fetchone()[0]
            self.connection.commit()
            return muscle_id
        except Exception as e:
            print(f"Error adding exercise secondary muscle: {e}")
            self.connection.rollback()
            return None
        finally:
            cursor.close()
    
    def remove_exercise_secondary_muscle(self, muscle_id):
        cursor = self.connection.cursor()
        try:
            query = "DELETE FROM exercise_secondary_muscles WHERE id = %s"
            cursor.execute(query, (muscle_id,))
            self.connection.commit()
            return cursor.rowcount > 0
        except Exception as e:
            print(f"Error removing exercise secondary muscle: {e}")
            self.connection.rollback()
            return False
        finally:
            cursor.close()
    
    # ====================================Exercise-Image Relationship====================================
    def exercise_image_exists(self, exercise_id, image_id):
        cursor = self.connection.cursor()
        query = "SELECT 1 FROM exercise_images WHERE id = %s AND exercise_id = %s"
        cursor.execute(query, (image_id, exercise_id))
        result = cursor.fetchone()
        cursor.close()
        return result is not None
    
    def add_exercise_image(self, exercise_id, image_path):
        cursor = self.connection.cursor()
        try:
            # Get the next available ID
            cursor.execute("SELECT MAX(id) FROM exercise_images")
            max_id = cursor.fetchone()[0]
            new_id = 1 if max_id is None else max_id + 1
            
            query = "INSERT INTO exercise_images (id, exercise_id, image_path) VALUES (%s, %s, %s) RETURNING id"
            cursor.execute(query, (new_id, exercise_id, image_path))
            image_id = cursor.fetchone()[0]
            self.connection.commit()
            return image_id
        except Exception as e:
            print(f"Error adding exercise image: {e}")
            self.connection.rollback()
            return None
        finally:
            cursor.close()
    
    def remove_exercise_image(self, image_id):
        cursor = self.connection.cursor()
        try:
            query = "DELETE FROM exercise_images WHERE id = %s"
            cursor.execute(query, (image_id,))
            self.connection.commit()
            return cursor.rowcount > 0
        except Exception as e:
            print(f"Error removing exercise image: {e}")
            self.connection.rollback()
            return False
        finally:
            cursor.close()