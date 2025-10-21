from configparser import ConfigParser
import psycopg2


class SportDAO:
    def __init__(self, local):
        credentials = ConfigParser()
        if local is True:
            try:
                credentials.read("credentials/local_cred.ini")
                self.connection = psycopg2.connect(
                    host=credentials["postgresql"]["host"],
                    port=credentials["postgresql"]["port"],
                    database=credentials["postgresql"]["database"],
                    user=credentials["postgresql"]["user"],
                    password=credentials["postgresql"]["password"],
                )
            except psycopg2.Error as err:
                print(
                    "Couldn't connect successfully. See below for more information:\n"
                )
                print(err)
        else:
            try:
                credentials.read("credentials/cloud_cred.ini")
                self.connection = psycopg2.connect(
                    host=credentials["postgresql"]["host"],
                    port=credentials["postgresql"]["port"],
                    database=credentials["postgresql"]["database"],
                    user=credentials["postgresql"]["user"],
                    password=credentials["postgresql"]["password"],
                )
            except psycopg2.Error as err:
                print(
                    "Couldn't connect successfully. See below for more information:\n"
                )
                print(err)

    def get_sport_popularity(self):
        cursor = self.connection.cursor()
        query = """
            SELECT s.name AS sport, COUNT(p.fk_athlete) AS athlete_count
            FROM practices p
            JOIN teams t ON p.fk_team = t.id
            JOIN sports s ON t.sport = s.id
            GROUP BY    s.name
            ORDER BY athlete_count DESC
            LIMIT 5;
        """
        cursor.execute(query)
        rows = cursor.fetchall()
        cursor.close()
        return rows
