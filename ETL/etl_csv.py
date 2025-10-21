import pandas as pd
from db_connection import create_connection

def extract_to_dataframe(path: str) -> pd.DataFrame:
    """
    This function reads data from a .csv file and loads it into a dataframe.

    Parameters:
    path (str): The path to the csv file.

    Returns:
    pd.Dataframe: A dataframe containing the data of the csv file.
    """

    dataframe = pd.read_csv(path) # Load all csv data to a dataframe.
    print(f"\nExtracted data successfully.")
    return dataframe


def transform_dataframe(dataframe: pd.DataFrame) -> pd.DataFrame:
    """
    This function transforms (cleans) a given dataframe.

    Parameters:
    dataframe (pd.Dataframe): The dataframe containing the data.

    Returns:
    pd.Dataframe: The transformed (cleaned) dataframe.
    """

    # Drop any rows with NaN values (it will drop rows where at least one elemnt is missing) which is what we want
    original_count = len(dataframe)
    cleaned_dataframe = dataframe.dropna()
    
    rows_removed = original_count - len(cleaned_dataframe)

    print(f"\nTransformed data successfully. {len(cleaned_dataframe)} rows after cleaning ({rows_removed} rows removed).")

    return cleaned_dataframe


def load_teams(dataframe: pd.DataFrame, local: bool) -> None:
    """
    This function loads teams data into the teams table in the database.

    Parameters:
    dataframe (pd.Dataframe): The dataframe containing the teams data.
    local (bool): TRUE if data is going to be loaded on a local database.
            FALSE if the data is going to be loaded on a cloud database.

    Returns:
    Nothing. This is a void type function.
    """
    if dataframe.empty:
        print("Warning: No team data to load.")
        return

    # Create connection and cursor based on 'local' parameter.
    connection, cursor = create_connection(local)
    records_inserted = 0

    try:
        # Iterate over each row
        for row in dataframe.itertuples():
            # Query for inserting data into teams table
            query = """INSERT INTO teams(id, name, sport) 
                      VALUES (%s, %s, %s)
                      ON CONFLICT (id) DO NOTHING"""
            
            # Values to be added into the teams table, with proper type handling
            values = [int(row.id),           # id should be an integer
                      str(row.name),         # name should be a string
                      int(row.sport)]        # sport should be an integer (FK to sports table)

            # Execute the query with the values
            cursor.execute(query, values)
            records_inserted += 1

        # Commit the transaction
        connection.commit()
        print(f"\nLoaded {records_inserted} team records successfully.")
        
    except Exception as e:
        connection.rollback()
        print(f"Error loading teams: {e}")
        
    finally:
        # Close the connection and cursor
        cursor.close()
        connection.close()


def load_practices(dataframe: pd.DataFrame, local: bool) -> None:
    """
    This function loads practice data into the practices table in the database.

    Parameters:
    dataframe (pd.Dataframe): The dataframe containing the practice data.
    local (bool): TRUE if data is going to be loaded on a local database.
            FALSE if the data is going to be loaded on a cloud database.

    Returns:
    Nothing. This is a void type function.
    """
    if dataframe.empty:
        print("Warning: No practice data to load.")
        return

    # Create connection and cursor based on 'local' parameter.
    connection, cursor = create_connection(local)
    records_inserted = 0

    try:
        # Iterate over each row
        for row in dataframe.itertuples():
            # Query for inserting data into practices table
            # Adjust the column names based on your actual practices table schema
            query = """INSERT INTO practices(fk_team, fk_athlete, season) 
                      VALUES (%s, %s, %s)
                      ON CONFLICT (fk_team, fk_athlete) DO NOTHING"""
            
            # Values to be added, with proper type handling
            # Adjust according to your actual CSV columns and data types
            values = [
                int(row.fk_team),                  # team_id - integer (FK)
                int(row.fk_athlete),               # athlete_id - integer (FK)
                str(row.season),                   # season - string
            ]

            # Execute the query with the values
            cursor.execute(query, values)
            records_inserted += 1

        # Commit the transaction
        connection.commit()
        print(f"\nLoaded {records_inserted} practice records successfully.")
        
    except Exception as e:
        connection.rollback()
        print(f"Error loading practices: {e}")
        
    finally:
        # Close the connection and cursor
        cursor.close()
        connection.close()

if __name__ == "__main__":
    # Paths to the csv files
    teams_path = "../dataset/teams_.csv"
    practices_path = "../dataset/practices.csv"
    
    # --- Process Teams ---
    print("\n=== PROCESSING TEAMS ===")
    
    # Extract
    teams_dataframe = extract_to_dataframe(teams_path)
    if not teams_dataframe.empty:
        print(f"Extracted {len(teams_dataframe)} teams")
        
        # Transform
        cleaned_teams_dataframe = transform_dataframe(teams_dataframe)
        
        # Load
        load_teams(cleaned_teams_dataframe, True)

    
    # --- Process Practices ---
    print("\n=== PROCESSING PRACTICES ===")
    
    # Extract
    practices_dataframe = extract_to_dataframe(practices_path)
    if not practices_dataframe.empty:
        print(f"Extracted {len(practices_dataframe)} practices")
        
        # Transform
        cleaned_practices_dataframe = transform_dataframe(practices_dataframe)
        
        # Load
        load_practices(cleaned_practices_dataframe, True)

    
    print("\n=== ETL PROCESS COMPLETED ===")