from app.db import get_db_connection


class ChampionshipDAO:
    def __init__(self, local):
        try:
            self.connection = get_db_connection(local)
        except Exception as e:
            print(f"Error connecting to db: {e}")
            raise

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
