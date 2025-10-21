from configparser import ConfigParser
import psycopg2


class ChampionDAO:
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

    def get_most_wins(self):
        cursor = self.connection.cursor()
        query = """
        SELECT t.id AS team_id, t.name, COUNT(c.id) AS total_wins
        FROM championships c
        JOIN teams t ON c.winner_team = t.id
        GROUP BY t.id, t.name
        ORDER BY total_wins DESC
        LIMIT 5;
        """
        cursor.execute(query)
        rows = cursor.fetchall()
        cursor.close()
        return rows
