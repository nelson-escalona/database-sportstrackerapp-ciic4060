from configparser import ConfigParser
import psycopg2

class TeamDAO():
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

    def get_all_teams(self):
        cursor = self.connection.cursor()
        query = "SELECT * FROM teams;"
        cursor.execute(query)
        result = []
        for row in cursor:
            result.append(row)
        cursor.close()
        return result

    def get_team_by_id(self, id):
        cursor = self.connection.cursor()
        query = "SELECT * FROM teams WHERE id = %s;"
        cursor.execute(query, (id,))
        result = cursor.fetchone()
        cursor.close()
        return result

    def create_team(self, name, sport_id):
        cursor = self.connection.cursor()
        query = "INSERT INTO teams (id, name, sport) VALUES ((SELECT (MAX(id)+1) FROM teams), %s, %s) RETURNING id;"
        cursor.execute(query, (name, sport_id))
        pid = cursor.fetchone()[0]
        self.connection.commit()
        cursor.close()
        return pid

    def update_team_by_id(self, id, name, sport_id):
        cursor = self.connection.cursor()
        query = "UPDATE teams SET name = %s, sport = %s WHERE id = %s RETURNING id;"
        cursor.execute(query, (name, sport_id, id))
        pid = cursor.fetchone()[0]
        self.connection.commit()
        cursor.close()
        return pid

    def delete_team_by_id(self, id):
        cursor = self.connection.cursor()
        query = "DELETE FROM teams WHERE id = %s;"
        cursor.execute(query, (id,))
        self.connection.commit()
        cursor.close()
        return id
