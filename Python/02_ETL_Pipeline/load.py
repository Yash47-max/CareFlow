
import os
import pandas as pd
import mysql.connector
from mysql.connector import Error
from dotenv import load_dotenv

# Locate the CareFlow root folder
PROJECT_ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

# Load private credentials from CareFlow/.env
load_dotenv(os.path.join(PROJECT_ROOT, ".env"))


def load_data(df):

    connection = None
    cursor = None

    try:
        # Connect using environment variables
        connection = mysql.connector.connect(
            host=os.getenv("DB_HOST"),
            user=os.getenv("DB_USER"),
            password=os.getenv("DB_PASSWORD"),
            database=os.getenv("DB_NAME")
        )

        cursor = connection.cursor()

        print("MySQL connection successful!")

        insert_query = """
            INSERT INTO ed_visits_etl (
                VMONTH, VDAYR, REGION, REGION_NAME,
                ARRTIME, ARRIVAL_HOUR, WAITTIME, LOV,
                IMMEDR, TRIAGE_CATEGORY, ADMITHOS, PATWT,
                ADISP, DISCHARGE_DESTINATION, BOARDED
            )
            VALUES (%s, %s, %s, %s, %s, %s, %s, %s,
                    %s, %s, %s, %s, %s, %s, %s)
        """

        # Convert missing values to SQL NULL
        clean_df = df.astype(object).where(pd.notna(df), None)

        records = list(clean_df.itertuples(index=False, name=None))

        # Replace previous ETL records
        cursor.execute("DELETE FROM ed_visits_etl")

        # Insert validated records
        cursor.executemany(insert_query, records)

        # Commit transaction
        connection.commit()

        print(f"Successfully loaded {cursor.rowcount} records!")

    except Error as e:

        if connection and connection.is_connected():
            connection.rollback()

        print("MySQL loading failed!")
        print(f"Error: {e}")

        raise

    finally:

        if cursor:
            cursor.close()

        if connection and connection.is_connected():
            connection.close()
            print("MySQL connection closed.")
