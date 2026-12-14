from db_connection import get_db_connection

try:
    connection = get_db_connection()

    print("PostgreSQL connected successfully!")

    connection.close()

    print("Database connection closed.")

except Exception as e:
    print("Database connection failed:", e)