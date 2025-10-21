from app.db import get_db_connection

class ExerciseTrendsDAO():
    def __init__(self, local):
        try: 
            self.connection = get_db_connection(local)
        except Exception as e:
            print(f"Error connecting to db: {e}")
            raise

    def get_most_performed_exercises(self):
        cursor = self.connection.cursor()
        query = """
            SELECT 
                e.id, 
                e.name, 
                COALESCE(COUNT(se.sport), 0) AS sports_related
            FROM exercises e
            LEFT JOIN sport_exercises se ON e.id = se.exercise
            GROUP BY e.id, e.name
            ORDER BY sports_related DESC
            LIMIT 5;
        """
        cursor.execute(query)
        result = cursor.fetchall()
        cursor.close()
        return result

    def get_exercises_by_muscle_group(self, muscle):
        cursor = self.connection.cursor()
        query = """
            SELECT DISTINCT e.id, e.name
            FROM exercises e
            LEFT JOIN exercise_primary_muscles pm ON e.id = pm.exercise_id
            LEFT JOIN exercise_secondary_muscles sm ON e.id = sm.exercise_id
            WHERE LOWER(pm.muscle) = LOWER(%s) OR LOWER(sm.muscle) = LOWER(%s);
        """
        cursor.execute(query, (muscle, muscle))
        result = cursor.fetchall()
        cursor.close()
        return result

    def get_most_complex_exercises(self):
        cursor = self.connection.cursor()
        query = """
            WITH muscle_counts AS (
                SELECT 
                    e.id AS exercise_id,
                    e.name,
                    COUNT(DISTINCT m.muscle) AS muscle_count,
                    ARRAY_AGG(DISTINCT m.muscle) AS muscle_groups
                FROM exercises e
                LEFT JOIN (
                    SELECT exercise_id, muscle FROM exercise_primary_muscles
                    UNION
                    SELECT exercise_id, muscle FROM exercise_secondary_muscles
                ) m ON e.id = m.exercise_id
                GROUP BY e.id, e.name
            ),
            max_count AS (
                SELECT MAX(muscle_count) AS max_muscles FROM muscle_counts
            )
            SELECT exercise_id, name, muscle_groups
            FROM muscle_counts
            JOIN max_count ON muscle_counts.muscle_count = max_count.max_muscles;
        """
        cursor.execute(query)
        result = cursor.fetchall()
        cursor.close()
        return result