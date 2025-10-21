from configparser import ConfigParser
import psycopg2

class ChampionshipDAO():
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

    def get_all_championships(self):
        cursor = self.connection.cursor()
        query = "SELECT * FROM championships;"
        cursor.execute(query)
        result = []
        for row in cursor:
            result.append(row)
        cursor.close()
        return result

    def get_championship_by_id(self, id):
        cursor = self.connection.cursor()
        query = "SELECT * FROM championships WHERE id = %s;"
        cursor.execute(query, (id,))
        result = cursor.fetchone()
        cursor.close()
        return result

    def create_championship(self, name, year, winner_team_id):
        cursor = self.connection.cursor()
        query = "INSERT INTO championships (id, name, winner_year, winner_team) VALUES ((SELECT (MAX(id)+1) FROM championships), %s, %s, %s) RETURNING id;"
        cursor.execute(query, (name, year, winner_team_id))
        pid = cursor.fetchone()[0]
        print(pid)
        self.connection.commit()
        cursor.close()
        return pid

    def update_championship_by_id(self, id, name, year, winner_team_id):
        cursor = self.connection.cursor()
        query = "UPDATE championships SET name = %s, winner_year = %s, winner_team = %s WHERE id = %s RETURNING id;"
        cursor.execute(query, (name, year, winner_team_id, id))
        pid = cursor.fetchone()[0]
        self.connection.commit()
        cursor.close()
        return pid

    def delete_championship_by_id(self, id):
        cursor = self.connection.cursor()
        query = "DELETE FROM championships WHERE id = %s;"
        cursor.execute(query, (id,))
        self.connection.commit()
        cursor.close()
        return id
