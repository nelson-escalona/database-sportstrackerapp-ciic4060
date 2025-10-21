import pandas as pd
from db_connection import create_connection

def extract_to_dataframe(path: str) -> pd.DataFrame:
    """
    This function reads data from a JSON file and loads it into a dataframe.

    Parameters:
    path (str): The path to the JSON file.

    Returns:
    pd.Dataframe: A dataframe containing the data of the JSON file.
    """

    dataframe = pd.read_json(path) # Load all JSON data to a dataframe.
    
    print("\nExtracted data successfully.")
    return dataframe


def transform_dataframe(dataframe: pd.DataFrame) -> pd.DataFrame:
    """
    This function transforms (cleans) a given dataframe.

    Parameters:
    dataframe (pd.Dataframe): The dataframe containing the data.

    Returns:
    pd.Dataframe: The transformed (cleaned) dataframe.

    NOTE: We need to check if this function can transform all the data in the JSON
    files or if we would need different cleaning for the other JSONs.
    """

    dataframe = dataframe.dropna() # Drop all rows that have NaN (No value) in any column.
    cleaned_dataframe = dataframe.sort_values(by='id', ascending=1) # Sort all rows by id in ascending order.

    print("\nTransformed data successfully.")
    return cleaned_dataframe


def load_exercises(dataframe: pd.DataFrame, local: bool) -> None:
    """
    This function loads exercises data into the exercises table in the database.

    Parameters:
    dataframe (pd.Dataframe): The dataframe containing the exercises data.
    local (bool): TRUE if data is going to be loaded on a local database.
            FALSE if the data is going to be loaded on a cloud database.

    Returns:
    Nothing. This is a void type function.
    """

    # Create connection and cursor based on 'local' parameter.
    connection, cursor = create_connection(local)

    # Iterate over each row. Using itertuples() instead of iterrows() since it's computationaly more efficient with bigger data sets.
    for row in dataframe.itertuples():
        # Query for inserting data into exercises.
        query = """INSERT INTO exercises(id, alter_id, name, force, level, mechanic, equipment, category) 
                     VALUES (%s, %s, %s, %s, %s, %s, %s, %s)"""
        
        # List of values to be added into the exercises table, all converted to string.
        values = [str(row.id),
                  str(row.alter_id),
                  str(row.name),
                  str(row.force),
                  str(row.level),
                  str(row.mechanic),
                  str(row.equipment),
                  str(row.category)]

        # Executes the query with the list of values.
        cursor.execute(query, values)

    # Commits queries and closes both, the connection and the cursor.
    connection.commit()
    cursor.close()
    connection.close()

    print("\nLoaded exercises data successfully.")


def load_sports(dataframe: pd.DataFrame, local: bool) -> None:
    """
    This function loads sports data into the sports table in the database.

    Parameters:
    dataframe (pd.Dataframe): The dataframe containing the sports data.
    local (bool): TRUE if data is going to be loaded on a local database.
                  FALSE if the data is going to be loaded on a cloud database.

    Returns:
    Nothing. This is a void type function.
    """

    # Create connection and cursor based on 'local' parameter.
    connection, cursor = create_connection(local)

    # Iterate over each row. Using itertuples() instead of iterrows() since it's computationaly more efficient with bigger data sets.
    for row in dataframe.itertuples():
        # Query for inserting data into sports.
        query = """INSERT INTO sports(id, name, gender, venue) 
                     VALUES (%s, %s, %s, %s)"""
        
        # List of values to be added into the sports table, all converted to string.
        values = [str(row.id),
                  str(row.name),
                  str(row.gender),
                  str(row.venue)]
        
        # Executes the query with the list of values.
        cursor.execute(query, values)

    # Commits queries and closes both, the connection and the cursor.
    connection.commit()
    cursor.close()
    connection.close()

    print("\nLoaded sports data successfully.")


def load_sport_exercises(dataframe: pd.DataFrame, local: bool) -> None:
    """
    This function loads the sports id and exercises id data into the sport_exercises table in the database.

    Parameters:
    dataframe (pd.Dataframe): The dataframe containing the sports data.
    local (bool): TRUE if data is going to be loaded on a local database.
                  FALSE if the data is going to be loaded on a cloud database.

    Returns:
    Nothing. This is a void type function.
    """

    # Create connection and cursor based on 'local' parameter.
    connection, cursor = create_connection(local)

    # Iterate over each row. Using itertuples() instead of iterrows() since it's computationaly more efficient with bigger data sets.
    for row in dataframe.itertuples():
        # Iterate over all the exercises attached to the specific sport in the row.
        for exercise_id in row.exercises:
            # Query for inserting data into sport_exercises.
            query = """INSERT INTO sport_exercises(sport, exercise) 
                        VALUES (%s, %s)"""
            
            # List of values to be added into the sport_exercises table, all converted to string.
            values = [str(row.id),
                    str(exercise_id)]
                        
            # Executes the query with the list of values.
            cursor.execute(query, values)

    # Commits queries and closes both, the connection and the cursor.
    connection.commit()
    cursor.close()
    connection.close()

    print("\nLoaded sport_exercises data successfully.")

def load_exercise_images(dataframe: pd.DataFrame, local: bool) -> None:
    """
    This function loads the exercises image data into the exercises_images table in the database.

    Parameters:
    dataframe (pd.Dataframe): The dataframe containing the exercises image data.
    local (bool): TRUE if data is going to be loaded on a local database.
                  FALSE if the data is going to be loaded on a cloud database.

    Returns:
    Nothing. This is a void type function.
    """

    # Create connection and cursor based on 'local' parameter.
    connection, cursor = create_connection(local)

    # Iterate over each row. Using itertuples() instead of iterrows() since it's computationaly more efficient with bigger data sets.
    for row in dataframe.itertuples():
        # Query for inserting data into exercise_images table.
        query = """INSERT INTO exercise_images(id, exercise_id, image_path) 
                     VALUES (%s, %s, %s)"""
        
        # List of values to be added into the exercise_images table, all converted to string.
        values = [str(row.id),
                  str(row.exercise_id),
                  str(row.image_path)]
        
        # Executes the query with the list of values.
        cursor.execute(query, values)

    # Commits queries and closes both, the connection and the cursor.
    connection.commit()
    cursor.close()
    connection.close()

    print("\nLoaded exercise_images data successfully.")

def load_primary_muscle(dataframe: pd.DataFrame, local: bool) -> None:
    """
    This function loads the primary muscle image data into the exercise_primary_muscles table in the database.

    Parameters:
    dataframe (pd.Dataframe): The dataframe containing the primary muscle exercises data.
    local (bool): TRUE if data is going to be loaded on a local database.
                  FALSE if the data is going to be loaded on a cloud database.

    Returns:
    Nothing. This is a void type function.
    """

    # Create connection and cursor based on 'local' parameter.
    connection, cursor = create_connection(local)

    # Iterate over each row. Using itertuples() instead of iterrows() since it's computationaly more efficient with bigger data sets.
    for row in dataframe.itertuples():
        # Query for inserting data into exercise_images table.
        query = """INSERT INTO exercise_primary_muscles(id, exercise_id, muscle) 
                     VALUES (%s, %s, %s)"""
        
        # List of values to be added into the exercise_images table, all converted to string.
        values = [str(row.id),
                  str(row.exercise_id),
                  str(row.muscle)]
        
        # Executes the query with the list of values.
        cursor.execute(query, values)

    # Commits queries and closes both, the connection and the cursor.
    connection.commit()
    cursor.close()
    connection.close()

    print("\nLoaded exercise_primary_muscles data successfully.")

def load_secondary_muscle(dataframe: pd.DataFrame, local: bool) -> None:
    """
    This function loads the secondary muscle data into the exercise_secondary_muscles table in the database.

    Parameters:
    dataframe (pd.Dataframe): The dataframe containing the secondary muscle data.
    local (bool): TRUE if data is going to be loaded on a local database.
                  FALSE if the data is going to be loaded on a cloud database.

    Returns:
    Nothing. This is a void type function.
    """

    # Create connection and cursor based on 'local' parameter.
    connection, cursor = create_connection(local)

    # Iterate over each row. Using itertuples() instead of iterrows() since it's computationaly more efficient with bigger data sets.
    for row in dataframe.itertuples():
        # Query for inserting data into exercise_images table.
        query = """INSERT INTO exercise_secondary_muscles(id, exercise_id, muscle) 
                     VALUES (%s, %s, %s)"""
        
        # List of values to be added into the exercise_images table, all converted to string.
        values = [str(row.id),
                  str(row.exercise_id),
                  str(row.muscle)]
        
        # Executes the query with the list of values.
        cursor.execute(query, values)

    # Commits queries and closes both, the connection and the cursor.
    connection.commit()
    cursor.close()
    connection.close()

    print("\nLoaded exercise_secondary_muscles data successfully.")

def load_instructions(dataframe: pd.DataFrame, local: bool) -> None:
    """
    This function loads the exercise instructions data into the exercise_instructions table in the database.

    Parameters:
    dataframe (pd.Dataframe): The dataframe containing the exercise instructions data.
    local (bool): TRUE if data is going to be loaded on a local database.
                  FALSE if the data is going to be loaded on a cloud database.

    Returns:
    Nothing. This is a void type function.
    """

    # Create connection and cursor based on 'local' parameter.
    connection, cursor = create_connection(local)

    # Iterate over each row. Using itertuples() instead of iterrows() since it's computationaly more efficient with bigger data sets.
    for row in dataframe.itertuples():
        # Query for inserting data into exercise_images table.
        query = """INSERT INTO exercise_instructions(id, exercise_id, instruction_number, instruction) 
                     VALUES (%s, %s, %s, %s)"""
        
        # List of values to be added into the exercise_images table, all converted to string.
        values = [str(row.id),
                  str(row.exercise_id),
                  str(row.instruction_number),
                  str(row.instruction)]
        
        # Executes the query with the list of values.
        cursor.execute(query, values)

    # Commits queries and closes both, the connection and the cursor.
    connection.commit()
    cursor.close()
    connection.close()

    print("\nLoaded exercise_instructions data successfully.")

# For now, the main function is just to test. Eventually we'll run everything here.
if __name__ == "__main__":
    # --- Change paths to your own paths. ---
    exercises_path = "../dataset/exercises.json"
    sports_path = "../dataset/sports_with_exercises.json"
    exercise_images_path = "../dataset/exercise_images.json"

    excercise_primary_muscle_path = "../dataset/exercise_primary_muscles.json"
    excercise_secondary_muscle_path = "../dataset/exercise_secondary_muscles.json"
    exercise_instructions = "../dataset/exercise_instructions.json"

    # --- Extract ---
    exercises_dataframe = extract_to_dataframe(exercises_path)
    sports_dataframe = extract_to_dataframe(sports_path)
    exercise_images_dataframe = extract_to_dataframe(exercise_images_path)

    primary_muscle_dataframe = extract_to_dataframe(excercise_primary_muscle_path)
    secondary_mucle_dataframe = extract_to_dataframe(excercise_secondary_muscle_path)
    instructions_dataframe = extract_to_dataframe(exercise_instructions)

    # --- Transform ---
    cleaned_exercises_dataframe = transform_dataframe(exercises_dataframe)
    cleaned_sports_dataframe = transform_dataframe(sports_dataframe)
    cleaned_exercise_images_dataframe = transform_dataframe(exercise_images_dataframe)

    cleaned_primary_muscle_dataframe = transform_dataframe(primary_muscle_dataframe)
    cleaned_secondary_mucle_dataframe = transform_dataframe(secondary_mucle_dataframe)
    cleaned_instructions_dataframe = transform_dataframe(instructions_dataframe)

    # --- Load ---
    load_exercises(cleaned_exercises_dataframe, True)
    load_sports(cleaned_sports_dataframe, True)
    load_sport_exercises(cleaned_sports_dataframe, True)
    load_exercise_images(cleaned_exercise_images_dataframe, True)

    load_primary_muscle(cleaned_primary_muscle_dataframe, True)
    load_secondary_muscle(cleaned_secondary_mucle_dataframe, True)
    load_instructions(cleaned_instructions_dataframe, True)