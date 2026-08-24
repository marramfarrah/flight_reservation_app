import sqlite3
from pathlib import Path

DB_PATH = Path(__file__).resolve().parent / "flights.db"

def get_connection():
    return sqlite3.connect(DB_PATH)

def initialize_database():
    with get_connection() as conn:
        conn.execute("""
            CREATE TABLE IF NOT EXISTS reservations (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                name TEXT NOT NULL,
                flight_number TEXT NOT NULL,
                departure TEXT NOT NULL,
                destination TEXT NOT NULL,
                date TEXT NOT NULL,
                seat_number TEXT NOT NULL
            )
        """)
        conn.commit()

def create_reservation(name, flight_number, departure, destination, date, seat_number):
    with get_connection() as conn:
        cursor = conn.execute("""
            INSERT INTO reservations
            (name, flight_number, departure, destination, date, seat_number)
            VALUES (?, ?, ?, ?, ?, ?)
        """, (name, flight_number, departure, destination, date, seat_number))
        conn.commit()
        return cursor.lastrowid

def get_reservations():
    with get_connection() as conn:
        return conn.execute("""
            SELECT id, name, flight_number, departure, destination, date, seat_number
            FROM reservations
            ORDER BY id DESC
        """).fetchall()

def get_reservation(reservation_id):
    with get_connection() as conn:
        return conn.execute("""
            SELECT id, name, flight_number, departure, destination, date, seat_number
            FROM reservations
            WHERE id = ?
        """, (reservation_id,)).fetchone()

def update_reservation(reservation_id, name, flight_number, departure, destination, date, seat_number):
    with get_connection() as conn:
        conn.execute("""
            UPDATE reservations
            SET name=?, flight_number=?, departure=?, destination=?, date=?, seat_number=?
            WHERE id=?
        """, (name, flight_number, departure, destination, date, seat_number, reservation_id))
        conn.commit()

def delete_reservation(reservation_id):
    with get_connection() as conn:
        conn.execute("DELETE FROM reservations WHERE id = ?", (reservation_id,))
        conn.commit()

initialize_database()
