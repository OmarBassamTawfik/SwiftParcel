import os
import psycopg

def get_connection():
    return psycopg.connect(os.environ["DATABASE_URL"])

if __name__ == "__main__":
    with get_connection() as conn:
        print(conn.execute("SELECT 1").fetchone())