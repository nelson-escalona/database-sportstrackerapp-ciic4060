# Imports
import sqlite3
import pandas as pd
from db_connection import create_connection

# Functions
def extract_from_sqlite(db_path: str, table_name: str) -> pd.DataFrame:
    """
    Extracts data from an SQLite database table and loads it into a Pandas DataFrame.

    Parameters:
    db_path (str): Path to the SQLite database file.
    table_name (str): Name of the table to extract.

    Returns:
    pd.DataFrame: Extracted data as a Pandas DataFrame.
    """
    conn = sqlite3.connect(db_path)
    query = f"SELECT * FROM {table_name}"
    dataframe = pd.read_sql_query(query, conn)
    conn.close()
    print(f"Extracted {len(dataframe)} rows from {table_name}.")
    return dataframe


def transform_dataframe(dataframe: pd.DataFrame, table_name: str) -> pd.DataFrame:
    """
    Cleans and transforms the extracted data.

    Parameters:
    dataframe (pd.DataFrame): The raw extracted data.

    Returns:
    pd.DataFrame: Cleaned DataFrame.
    """
    # Drop duplicates
    dataframe = dataframe.drop_duplicates()

    # Handle missing values intelligently
    if "id" in dataframe.columns:
        dataframe = dataframe.dropna(subset=["id"])  # Ensure primary keys are not NULL
    
    # Convert numeric columns if applicable
    for col in dataframe.select_dtypes(include=["object"]).columns:
        dataframe[col] = dataframe[col].astype(str)  # Ensure text fields are strings

    for col in dataframe.select_dtypes(include=["int64", "float64"]).columns:
        dataframe[col] = pd.to_numeric(dataframe[col], errors='coerce')  # Ensure numeric fields are clean
    
    print(f"Transformed {table_name} data successfully.")
    return dataframe


def load_to_postgres(dataframe: pd.DataFrame, table_name: str, local: bool):
    """
    Loads cleaned data into PostgreSQL.

    Parameters:
    dataframe (pd.DataFrame): The cleaned data.
    table_name (str): The name of the PostgreSQL table.
    local (bool): Whether to use a local or cloud database.
    """
    connection, cursor = create_connection(local)

    # Generate dynamic query based on DataFrame columns
    columns = ", ".join(dataframe.columns)
    placeholders = ", ".join(["%s"] * len(dataframe.columns))
    query = f"""
    INSERT INTO {table_name} ({columns}) 
    VALUES ({placeholders}) 
    ON CONFLICT (id) DO UPDATE SET 
    {', '.join([f"{col} = EXCLUDED.{col}" for col in dataframe.columns if col != 'id'])}
    """

    for row in dataframe.itertuples(index=False, name=None):
        cursor.execute(query, row)

    connection.commit()
    cursor.close()
    connection.close()
    print(f"Loaded {len(dataframe)} records into {table_name}.")


# Main
if __name__ == "__main__":
    # Paths to the .db files 
    db1_path = "../dataset/athletes.db"
    db2_path = "../dataset/championships.db"

    # Table names in SQLite
    athletes_table = "athletes"
    championships_table = "championships"

    # Extract data
    athletes_df = extract_from_sqlite(db1_path, athletes_table)
    championships_df = extract_from_sqlite(db2_path, championships_table)

    # Transform data
    athletes_df_cleaned = transform_dataframe(athletes_df, athletes_table)
    championships_df_cleaned = transform_dataframe(championships_df, championships_table)

    # Load data into PostgreSQL
    load_to_postgres(athletes_df_cleaned, "athletes", local = True)
    load_to_postgres(championships_df_cleaned, "championships", local = True)