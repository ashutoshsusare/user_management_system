from app.utils.database import Database

def create_tables():
    conn = Database.get_db_connection()
    cursor = conn.cursor()

    create_user_table = """
    CREATE TABLE IF NOT EXISTS users (
        id INT AUTO_INCREMENT PRIMARY KEY,
        username VARCHAR(100) NOT NULL UNIQUE,
        email VARCHAR(150) NOT NULL UNIQUE,
        password_hash VARCHAR(255) NOT NULL,
        created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
    );
    """

    try:
        cursor.execute(create_user_table)
        conn.commit()
        print("[SUCCESS] 'users' table created (if it didn’t exist). ✅")
    except Exception as e:
        print("[ERROR] Failed to create table:", e)
    finally:
        cursor.close()
        conn.close()

if __name__ == "__main__":
    create_tables()
