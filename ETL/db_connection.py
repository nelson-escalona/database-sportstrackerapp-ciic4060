import psycopg2
from configparser import ConfigParser

"""
Creates a connection to the database using a .ini file for the credentials.

Usage: 

    1. When testing queries or executing scripts, use the local database.
        connection, cursor = create_connection(local=True)

    2. When deploying the application, use the cloud database.

        connection, cursor = create_connection(local=False)
Parameters:
local -> Boolean that states if the connection is to the local database or to the cloud database.

Returns:
The connection and a cursor to the database.
"""
def create_connection(local):
    credentials = ConfigParser()

    if local is True:
        try:
            credentials.read('credentials/local_cred.ini')
            connection = psycopg2.connect(host=credentials['postgresql']['host'], 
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
            connection = psycopg2.connect(host=credentials['postgresql']['host'], 
                                        port=credentials['postgresql']['port'],
                                        database=credentials['postgresql']['database'],
                                        user=credentials['postgresql']['user'],
                                        password=credentials['postgresql']['password']
                                        )
        except psycopg2.Error as err:
            print("Couldn't connect successfully. See below for more information:\n")
            print(err)
    
    cursor = connection.cursor()
    
    return connection, cursor