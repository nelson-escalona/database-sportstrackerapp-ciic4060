from configparser import ConfigParser
import psycopg2


def get_db_connection(local):
    """
    Creates a database connection using credentials from configuration files.

    Args:
        local: Boolean flag to determine whether to use local or cloud credentials

    Returns:
        A PostgreSQL database connection object
    """
    credentials = ConfigParser()

    path = "credentials/local_cred.ini" if local else "credentials/cloud_cred.ini"

    try:
        credentials.read(path)
    except FileNotFoundError:
        raise FileNotFoundError(f"Credentials weren't found at: {path}")

    if "postgresql" not in credentials:
        available_sections = credentials.sections()
        raise KeyError(
            f"'postgresql' section not found in {path}. Available sections: {available_sections}"
        )

    try:
        connection = psycopg2.connect(
            host=credentials["postgresql"]["host"],
            port=credentials["postgresql"]["port"],
            database=credentials["postgresql"]["database"],
            user=credentials["postgresql"]["user"],
            password=credentials["postgresql"]["password"],
        )
        return connection
    except psycopg2.Error as err:
        print(f"Database connection error with {path}:")
        print(err)
        raise
