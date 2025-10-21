from Phase_3.db import get_db_connection


class ChatBotDAO:
    def __init__(self, local):
        try:
            self.connection = get_db_connection(local)
        except Exception as e:
            print(f"Error connecting to db: {e}")
            raise

    def insertFragment(self, exercise_id, text_chunk, embedding):
        cursor = self.connection.cursor()
        query = "INSERT INTO exercise_embeddings (exercise_id, text_chunk, embedding) VALUES (%s, %s, %s);"
        cursor.execute(query, (exercise_id, text_chunk, embedding))
        self.connection.commit()

    def getFragments(self, embedding):
        cursor = self.connection.cursor()
        query = "SELECT exercise_id, text_chunk FROM exercise_embeddings ORDER BY embedding <-> %s, id LIMIT 10;"
        cursor.execute(query, (embedding,))
        result = []
        for row in cursor:
            result.append(row)
        return result
