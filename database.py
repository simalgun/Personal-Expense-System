# database.py - saves and loads data with SQLite
import sqlite3
from config import DB_NAME, CATEGORIES

def connect():
    conn = sqlite3.connect(DB_NAME, autocommit=True)
    conn.execute("PRAGMA foreign_keys = ON")
    conn.executescript("""
    CREATE TABLE IF NOT EXISTS categories (
        id INTEGER PRIMARY KEY, name TEXT);
    CREATE TABLE IF NOT EXISTS expenses (
        id INTEGER PRIMARY KEY, category_id INTEGER, amount REAL,
        FOREIGN KEY(category_id) REFERENCES categories(id));""")
    sql = "INSERT INTO categories VALUES (?, ?)"
    if conn.execute("SELECT id FROM categories").fetchone() is None:
        conn.executemany(sql, CATEGORIES.items())
    return conn

def get_expenses(conn):
    sql = """SELECT c.name, e.amount FROM expenses AS e
    JOIN categories AS c ON c.id = e.category_id"""
    return conn.execute(sql).fetchall()
