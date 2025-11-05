import mysql.connector
from flask import g, has_app_context
import sys, os

# ✅ Ensure config.py can be imported correctly
sys.path.append(os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))))

from config import Config


class Database:
    """Handles MySQL database connections and queries."""

    @staticmethod
    def get_db_connection():
        """Establish and return a MySQL connection."""
        try:
            # Use existing connection if inside Flask app context
            if has_app_context() and hasattr(g, '_database'):
                return g._database

            print("[INFO] Creating direct DB connection (no Flask app context)...")

            conn = mysql.connector.connect(
                host=Config.MYSQL_HOST,
                user=Config.MYSQL_USER,
                password=Config.MYSQL_PASSWORD,
                database=Config.MYSQL_DB,
                port=Config.MYSQL_PORT
            )

            print("[SUCCESS] Database connection established ✅")
            return conn

        except Exception as e:
            print(f"[ERROR] Failed to connect to database: {e}")
            raise e

    @staticmethod
    def close_connection(conn):
        """Close the given database connection."""
        try:
            if conn:
                conn.close()
                print("[INFO] Database connection closed.")
        except Exception as e:
            print(f"[ERROR] Failed to close connection: {e}")

    @staticmethod
    def execute_query(query, params=None, fetch=False):
        """
        Execute an SQL query.
        :param query: SQL query string
        :param params: Tuple or list of parameters
        :param fetch: Whether to fetch results
        :return: Fetched rows or last inserted ID
        """
        print(f"[DEBUG] Executing query: {query}")
        conn = None
        cursor = None

        try:
            conn = Database.get_db_connection()
            cursor = conn.cursor(dictionary=True)
            cursor.execute(query, params or ())

            if fetch:
                result = cursor.fetchall()
                print(f"[SUCCESS] Fetched {len(result)} rows.")
            else:
                conn.commit()
                result = cursor.lastrowid
                print(f"[SUCCESS] Query executed. Last inserted ID: {result}")

            return result

        except Exception as e:
            if conn:
                conn.rollback()
            print(f"[ERROR] Query failed: {e}")
            raise e

        finally:
            if cursor:
                cursor.close()
            if conn:
                Database.close_connection(conn)


# ✅ Optional shortcut for backward compatibility
def get_db_connection():
    """Shortcut for older imports."""
    return Database.get_db_connection()


# ✅ Standalone test mode
if __name__ == "__main__":
    print("[TEST] Running database.py standalone...")

    try:
        conn = Database.get_db_connection()
        cursor = conn.cursor()
        cursor.execute("SELECT 1;")
        result = cursor.fetchone()
        print(f"[TEST] Query result: {result}")
        Database.close_connection(conn)
    except Exception as e:
        print("[TEST ERROR]", e)
