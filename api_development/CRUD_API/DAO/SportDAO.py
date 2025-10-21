from configparser import ConfigParser
import psycopg2

class SportDAO():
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

    def get_all_sports(self):
        cursor = self.connection.cursor()
        query = "SELECT * FROM sports;"
        cursor.execute(query)
        result = []
        for row in cursor:
            result.append(row)
        cursor.close()
        return result

    def get_sport_by_id(self, id):
        cursor = self.connection.cursor()
        query = "SELECT * FROM sports WHERE id = %s;"
        cursor.execute(query, (id,))
        result = cursor.fetchone()
        cursor.close()
        return result

    def get_exercises_by_sport(self, id):
        cursor = self.connection.cursor()
        query = "SELECT id, alter_id, name, force, level, mechanic, equipment, category FROM exercises NATURAL JOIN sport_exercises WHERE sport_exercises.sport = %s AND exercises.id = sport_exercises.exercise;"
        cursor.execute(query, (id,))
        result = cursor.fetchall()
        cursor.close()
        return result

    def create_sport(self, name, gender, venue):
        cursor = self.connection.cursor()
        query = "INSERT INTO sports (id, name, gender, venue) VALUES ((SELECT (MAX(id)+1) FROM sports), %s, %s, %s) RETURNING id;"
        cursor.execute(query, (name, gender, venue))
        pid = cursor.fetchone()[0]
        self.connection.commit()
        cursor.close()
        return pid

    def update_sport_by_id(self, id, name, gender, venue):
        cursor = self.connection.cursor()
        query = "UPDATE sports SET name = %s, gender = %s, venue = %s WHERE id = %s RETURNING id;"
        cursor.execute(query, (name, gender, venue, id))
        pid = cursor.fetchone()[0]
        self.connection.commit()
        cursor.close()
        return pid

    def delete_sport_by_id(self, id):
        cursor = self.connection.cursor()
        query = "DELETE FROM sports WHERE id = %s;"
        cursor.execute(query, (id,))
        self.connection.commit()
        cursor.close()
        return id
