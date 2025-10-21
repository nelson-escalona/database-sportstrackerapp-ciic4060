from configparser import ConfigParser
import psycopg2


class TeamDAO:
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

    def get_top_teams(self):
        cursor = self.connection.cursor()
        query = """
            SELECT 
            t.id AS team_id,
            t.name,
            s.name AS sport,
            COUNT(c.id) AS championships_won
            FROM
            championships c
            JOIN
            teams t ON c.winner_team = t.id
            JOIN
            sports s ON t.sport = s.id
            GROUP BY
            t.id, t.name, s.name
            ORDER BY
            championships_won DESC
            LIMIT 3;
        """
        cursor.execute(query)
        rows = cursor.fetchall()
        cursor.close()
        return rows

    def get_sport_distribution(self):
        cursor = self.connection.cursor()
        query = """ SELECT s.name AS sport, COUNT(t.id) AS team_count
                    FROM teams t
                    JOIN sports s ON t.sport = s.id
                    GROUP BY s.name
                    ORDER BY team_count DESC; """
        cursor.execute(query)
        rows = cursor.fetchall()
        cursor.close()
        return rows
