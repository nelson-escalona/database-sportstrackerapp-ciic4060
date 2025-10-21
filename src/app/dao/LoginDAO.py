from app.db import get_db_connection


class LoginDAO:
    def __init__(self, local):
        try:
            self.connection = get_db_connection(local)
        except Exception as e:
            print(f"Error connecting to db: {e}")
            raise

    def create_user(self, username, password, first_name, last_name, email):
        cursor = self.connection.cursor()
        query = "INSERT INTO users (username, password, first_name, last_name, email) VALUES (%s, %s, %s, %s, %s) RETURNING id;"
        cursor.execute(query, (username, password, first_name, last_name, email))
        pid = cursor.fetchone()[0]
        self.connection.commit()
        cursor.close()
        return pid

    def get_login(self, username):
        cursor = self.connection.cursor()
        query = "SELECT password FROM users WHERE username = %s;"
        cursor.execute(query, (username,))
        result = cursor.fetchone()
        cursor.close()
        if result == None:
            result = "username_invalid"
            return result
        else:
            return result[0]

    def check_username(self, username):
        cursor = self.connection.cursor()
        query = "SELECT 1 FROM users WHERE username = %s;"
        cursor.execute(query, (username,))
        result = cursor.fetchone()
        if result:
            return True
        else:
            return False
