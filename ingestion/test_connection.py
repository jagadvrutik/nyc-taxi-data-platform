import os
import snowflake.connector
from dotenv import load_dotenv


# Load credentials from the .env file
load_dotenv()

# Connect to Snowflake
conn = snowflake.connector.connect(
    account=os.getenv("SNOWFLAKE_ACCOUNT"),
    user=os.getenv("SNOWFLAKE_USER"),
    password=os.getenv("SNOWFLAKE_PASSWORD"),
    role=os.getenv("SNOWFLAKE_ROLE"),
    warehouse=os.getenv("SNOWFLAKE_WAREHOUSE"),
    database=os.getenv("SNOWFLAKE_DATABASE"),
    schema=os.getenv("SNOWFLAKE_SCHEMA"),
)

try:
    cursor = conn.cursor()

    try:
        cursor.execute("""
            SELECT
                CURRENT_USER(),
                CURRENT_ROLE(),
                CURRENT_WAREHOUSE()
        """)

        result = cursor.fetchone()

        print("Connected successfully!")
        print("User:", result[0])
        print("Role:", result[1])
        print("Warehouse:", result[2])

    finally:
        cursor.close()

finally:
    conn.close()