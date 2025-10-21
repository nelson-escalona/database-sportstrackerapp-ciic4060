# The file to run all the etl scripts from a single entry point 
#       once all teamates have finished their scripts

"""
ETL Runner - Executes all data import processes from a single command

Usage:
    # Run on local database:
    python3 ETL/__main__.py

    # Run on remote (Heroku) database:
    python3 ETL/__main__.py remote
"""

import sys

# Import individual ETL modules
from etl_json import (
    extract_to_dataframe as extract_json, 
    transform_dataframe as transform_json,
    load_exercises, 
    load_sports, 
    load_sport_exercises, 
    load_exercise_images,
    load_primary_muscle,
    load_secondary_muscle,
    load_instructions
)
from etl_csv import (
    extract_to_dataframe as extract_csv,
    transform_dataframe as transform_csv,
    load_teams, 
    load_practices
)

# For future use with SQLite sources
from etl_db import (
    extract_from_sqlite as extract_db,
    transform_dataframe as transform_db,
    load_to_postgres as load_db
)


def run_json_etl(use_local_db):
    try:
        # === Exercises ===
        print("\nProcessing exercises...")
        exercises_path = "dataset/exercises.json"
        exercises_df = extract_json(exercises_path)
        transformed_exercises = transform_json(exercises_df)
        load_exercises(transformed_exercises, use_local_db)
        print("\n✓ Exercises data loaded successfully")
    
        # === Sports ===
        print("\nProcessing sports...")
        sports_path = "dataset/sports_with_exercises.json"
        sports_df = extract_json(sports_path)
        transformed_sports = transform_json(sports_df)
        load_sports(transformed_sports, use_local_db)
        print("\n✓ Sports data loaded successfully")
        
        # === Sport Exercises ===
        print("\nProcessing sport-exercise relationships...")
        # We reuse the transformed sports dataframe for the sport-exercise relationships
        load_sport_exercises(transformed_sports, use_local_db)
        print("\n✓ Sport-exercises relationships loaded successfully")
        
        # === Exercise Images ===
        print("\nProcessing exercise images...")
        images_path = "dataset/exercise_images.json"
        images_df = extract_json(images_path)
        transformed_images = transform_json(images_df)
        load_exercise_images(transformed_images, use_local_db)
        print("\n✓ Exercise images loaded successfully")

        # === Exercises Primary Muscles ===
        print("\nProcessing exercises primary muscles...")
        exercises_primary_muscles_path = "dataset/exercise_primary_muscles.json"
        primary_muscles_dataframe = extract_json(exercises_primary_muscles_path)
        transformed_primary_muscles = transform_json(primary_muscles_dataframe)
        load_primary_muscle(transformed_primary_muscles, use_local_db)
        print("\n✓ Exercises primary muscles data loaded successfully")

        # === Exercises Secondary Muscles ===
        print("\nProcessing exercises secondary muscles...")
        exercises_secondary_muscles_path = "dataset/exercise_secondary_muscles.json"
        secondary_muscles_dataframe = extract_json(exercises_secondary_muscles_path)
        transformed_secondary_muscles = transform_json(secondary_muscles_dataframe)
        load_secondary_muscle(transformed_secondary_muscles, use_local_db)
        print("\n✓ Exercises secondary muscles data loaded successfully")

        # === Exercises Secondary Muscles ===
        print("\nProcessing exercises instructions...")
        exercises_instructions_path = "dataset/exercise_instructions.json"
        exercise_instructions_dataframe = extract_json(exercises_instructions_path)
        transformed_exercise_instruction = transform_json(exercise_instructions_dataframe)
        load_instructions(transformed_exercise_instruction, use_local_db)
        print("\n✓ Exercises secondary muscles data loaded successfully")
    
    except Exception as e:
        print(f"\n Error in JSON ETL: {str(e)}")


def run_csv_etl(use_local_db):
    try:
        # === Teams ===
        print("\nProcessing teams...")
        teams_path = "dataset/teams_.csv"
        teams_df = extract_csv(teams_path)
        transformed_teams = transform_csv(teams_df)
        load_teams(transformed_teams, use_local_db)
        print("\n✓ Teams data loaded successfully")
        
        # Processed athletes in the db ETL in this method becuase of the foreign key constraint

        # === Athletes ===
        print("\nProcessing athletes...")
        athletes_path = "dataset/athletes.db"
        athletes_df = extract_db(athletes_path, "athletes")
        transformed_athletes = transform_db(athletes_df, "athletes")
        load_db(transformed_athletes, "athletes", use_local_db)
        print("\n✓ Athletes data loaded successfully")

        # === Practices ===
        print("\nProcessing practices...")
        practices_path = "dataset/practices.csv"
        practices_df = extract_csv(practices_path)
        transformed_practices = transform_csv(practices_df)
        load_practices(transformed_practices, use_local_db)
        print("\n✓ Practices data loaded successfully")
    
    except Exception as e:
        print(f"\n Error in CSV ETL: {str(e)}")

def run_db_etl(use_local_db):
    try:
        # === Athletes ===
        print("\Athletes table already processde...")
        # === Championships ===
        print("\nProcessing championships...")
        championships_path = "dataset/championships.db"
        championships_df = extract_db(championships_path, "championships")
        transformed_championships = transform_db(championships_df, "championships")
        load_db(transformed_championships, "championships", use_local_db)
        print("\n✓ Championships data loaded successfully")
    
    except Exception as e:
        print(f"\n Error in DB ETL: {str(e)}")

"""
How the remote parameter works

The remote parameter is used to determine whether the ETL processes should be run on a local database or a remote database (Heroku).

Inside the connection.py file, the create_connection() 
    function checks the value of the local parameter to determine which database to connect to.

    In the ETL runner script here, we pass the 'remote' parameter as an argument to the script.

    If the 'remote' argument is provided, the use_local_db variable is set to False,
        which means the ETL processes will be run on the remote (Heroku) database.

    If the 'remote' argument is not provided, or any other value is provided,
        the use_local_db variable is set to True, and the ETL processes will be run on the local database.
"""
if __name__ == "__main__":
    # Simple command line handling - just check for 'remote' argument
    use_local_db = len(sys.argv) <= 1 or sys.argv[1].lower() != 'remote'
    db_type = "local" if use_local_db else "remote (Heroku)"
    
    print(f"\n=== Starting ETL process using {db_type} database ===")
    
    # Run ETL processes
    json_success = run_json_etl(use_local_db)
    csv_success = run_csv_etl(use_local_db)
    db_success = run_db_etl(use_local_db)
    
    
    print("\n=== ETL Process Complete ===")
    
    # Exit with appropriate status code
    sys.exit(0 if json_success and csv_success else 1)