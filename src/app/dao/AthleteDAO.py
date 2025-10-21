from app.db import get_db_connection

class AthleteDAO():
    def __init__(self, local):
        try: 
            self.connection = get_db_connection(local)
        except Exception as e:
            print(f"Error connecting to db: {e}")
            raise

    def get_all_athletes(self):
        cursor = self.connection.cursor()
        query = "SELECT * FROM athletes;"
        cursor.execute(query)
        result = []
        for row in cursor:
            result.append(row)
        cursor.close()
        return result

    def get_athlete_by_id(self, id):
        cursor = self.connection.cursor()
        query = "SELECT * FROM athletes WHERE id = %s;"
        cursor.execute(query, (id,))
        result = cursor.fetchone()
        cursor.close()
        return result

    def create_athlete(self, name, age, gender, height, weight):
        cursor = self.connection.cursor()
        query = "INSERT INTO athletes (id, name, age, gender, height, weight) VALUES ((SELECT (MAX(id)+1) FROM athletes), %s, %s, %s, %s, %s) RETURNING id;"
        cursor.execute(query, (name, age, gender, height, weight))
        pid = cursor.fetchone()[0]
        self.connection.commit()
        cursor.close()
        return pid

    def update_athlete_by_id(self, id, name, age, gender, height, weight):
        cursor = self.connection.cursor()
        query = "UPDATE athletes SET name = %s, age = %s, gender = %s, height = %s, weight = %s WHERE id = %s RETURNING id;"
        cursor.execute(query, (name, age, gender, height, weight, id))
        pid = cursor.fetchone()[0]
        self.connection.commit()
        cursor.close()
        return pid

    def delete_athlete_by_id(self, id):
        cursor = self.connection.cursor()
        query = "DELETE FROM athletes WHERE id = %s;"
        cursor.execute(query, (id,))
        self.connection.commit()
        cursor.close()
        return id
