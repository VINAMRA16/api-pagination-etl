import sqlite3
from config import DB_NAME

def load_to_db(df):

    if df is None or df.empty:
        print("Nothing to Load")
        return
    
    print("Opening Database Vault")

    try:
        conn = sqlite3.connect(DB_NAME)
        cursor = conn.cursor()

        cursor.execute("""CREATE TABLE IF NOT EXISTS customer(
                       id INTEGER PRIMARY KEY AUTOINCREMENT,
                       first_name TEXT,
                       last_name TEXT,
                       gender TEXT,
                       email TEXT UNIQUE,
                       country TEXT,
                       age INTEGER
                       )
                       """)
        
        for _, row in df.iterrows():
            sql = """INSERT INTO customer(first_name,last_name,gender,email,country,age)
            VALUES (?,?,?,?,?,?)
            ON CONFLICT(email) DO UPDATE SET 
            first_name = excluded.first_name,
            last_name = excluded.last_name,
            gender = excluded.gender,
            country = excluded.country,
            age = excluded.age
                   """
            
            cursor.execute(sql , (row.get('first_name'),row.get('last_name'),row.get('gender'),row.get('email'),row.get('country'),row.get('age')))

        conn.commit()
        print("Data Successfilly Injeccted")

    except sqlite3.Error as e:
        print(f"Database Error : {e}")

    finally:
        if 'conn' in locals() and conn:
            cursor.close()
            conn.close()
            print("Vault Locked Safely")
