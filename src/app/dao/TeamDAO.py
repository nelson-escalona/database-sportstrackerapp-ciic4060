from app.db import get_db_connection


class TeamDAO:
    def __init__(self, local):
        try:
            self.connection = get_db_connection(local)
        except Exception as e:
            print(f"Error connecting to db: {e}")
            raise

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
