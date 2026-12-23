import sqlite3
import os
from flask import g

DATABASE = 'database.db'

def get_db():
    """Returns a SQLite connection with row_factory and foreign keys enabled."""
    db = getattr(g, '_database', None)
    if db is None:
        db = g._database = sqlite3.connect(DATABASE)
        db.row_factory = sqlite3.Row
        # Enable foreign keys
        db.execute("PRAGMA foreign_keys = ON")
    return db

def init_db():
    """Creates all tables using CREATE TABLE IF NOT EXISTS."""
    db = sqlite3.connect(DATABASE)
    with db:
        db.execute("""
            CREATE TABLE IF NOT EXISTS users (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                username TEXT UNIQUE NOT NULL,
                password TEXT NOT NULL
            )
        """)
        db.execute("""
            CREATE TABLE IF NOT EXISTS expenses (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                user_id INTEGER NOT NULL,
                category TEXT NOT NULL,
                amount REAL NOT NULL,
                date TEXT NOT NULL,
                description TEXT,
                FOREIGN KEY (user_id) REFERENCES users (id) ON DELETE CASCADE
            )
        """)
    print("Database initialized.")

def seed_db():
    """Inserts sample data for development."""
    db = sqlite3.connect(DATABASE)
    with db:
        # Check if users already exist to avoid duplicates
        cursor = db.execute("SELECT COUNT(*) FROM users")
        if cursor.fetchone()[0] == 0:
            # Add a sample user (password: 'password123' - in real app would be hashed)
            db.execute("INSERT INTO users (username, password) VALUES (?, ?)",
                      ('demo_user', 'scrypt:32768:8:1$uH...')) # Placeholder hash

            user_id = db.execute("SELECT id FROM users WHERE username = 'demo_user'").fetchone()[0]

            # Add sample expenses
            expenses = [
                (user_id, 'Bills', 4500.0, '2026-03-01', 'Electricity bill'),
                (user_id, 'Food', 3200.0, '2026-03-05', 'Grocery shopping'),
                (user_id, 'Health', 2050.0, '2026-03-10', 'Pharmacy'),
                (user_id, 'Transport', 1800.0, '2026-03-15', 'Fuel refill')
            ]
            db.executemany("""
                INSERT INTO expenses (user_id, category, amount, date, description)
                VALUES (?, ?, ?, ?, ?)
            """, expenses)
            print("Database seeded with sample data.")
        else:
            print("Database already seeded.")

if __name__ == "__main__":
    init_db()
    seed_db()
