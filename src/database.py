import sqlite3
from config import DB_PATH

def get_connection():
    return sqlite3.connect(DB_PATH)

def create_tables():
    """Create the table if it doesn't exist."""
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS flight_prices (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            collected_at TEXT,
            origin TEXT,
            destination TEXT,
            price REAL,
            currency TEXT
        )
    """)

    conn.commit()
    conn.close()

def insert_price(collected_at, origin, destination, price, currency):
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("""
        INSERT INTO flight_prices (collected_at, origin, destination, price, currency)
        VALUES (?, ?, ?, ?, ?)
    """, (collected_at, origin, destination, price, currency))

    conn.commit()
    conn.close()
