import sqlite3
from pathlib import Path

DB_PATH = Path(__file__).parent / "dietitian.db"

def get_connection():
    return sqlite3.connect(DB_PATH)

def init_db():
    with get_connection() as conn:
        cursor = conn.cursor()
        cursor.execute("""
          CREATE TABLE IF NOT EXISTS clients (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    full_name TEXT NOT NULL ,
                    phone TEXT,
                    birth_year INTEGER,
                    height_cm REAL,
                    created_at TEXT DEFAULT (datetime('now'))      
                       )
""")
        cursor.execute("""
           CREATE TABLE IF NOT EXISTS bmi_records (
                       id INTEGER PRIMARY KEY AUTOINCREMENT ,
                       client_id INTEGER NOT NULL , 
                       record_date TEXT DEFAULT (datetime('now')),
                       weight_kg REAL NOT NULL ,
                       bmi REAL NOT NULL ,
                       FOREIGN KEY (client_id) REFERENCES clients(id)
                       
                       )
""")
        cursor.execute("""
           CREATE TABLE IF NOT EXISTS diet_plans(
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            client_id INTEGER NOT NULL,
            diet_type TEXT NOT NULL,
            start_date TEXT DEFAULT(date('now')),
            end_date TEXT,
            FOREIGN KEY (client_id) REFERENCES clients(id)
                       )
""")
        conn.commit()