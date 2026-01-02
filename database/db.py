import sqlite3
import datetime

import os

# Use absolute path for DB to avoid CWD issues
BASE_DIR = os.path.dirname(os.path.abspath(__file__))
DB_NAME = os.path.join(BASE_DIR, 'expenses.db')

def get_connection():
    conn = sqlite3.connect(DB_NAME, check_same_thread=False)
    return conn

def init_db():
    conn = get_connection()
    c = conn.cursor()
    
    # Categories Table
    c.execute('''
        CREATE TABLE IF NOT EXISTS categories (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT UNIQUE NOT NULL
        )
    ''')
    
    # Transactions Table
    c.execute('''
        CREATE TABLE IF NOT EXISTS transactions (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            date TEXT NOT NULL,
            amount REAL NOT NULL,
            category TEXT NOT NULL,
            note TEXT
        )
    ''')
    
    # Seed default categories if empty
    c.execute('SELECT count(*) FROM categories')
    if c.fetchone()[0] == 0:
        defaults = ['Food', 'Travel', 'Sports', 'Apparel', 'Entertainment', 'Education', 'Others']
        c.executemany('INSERT INTO categories (name) VALUES (?)', [(d,) for d in defaults])
        
    conn.commit()
    conn.close()

def add_transaction(date, amount, category, note):
    conn = get_connection()
    c = conn.cursor()
    c.execute('INSERT INTO transactions (date, amount, category, note) VALUES (?, ?, ?, ?)',
              (date, amount, category, note))
    conn.commit()
    conn.close()

def get_transactions():
    conn = get_connection()
    c = conn.cursor()
    c.execute('SELECT date, amount, category, note FROM transactions ORDER BY date DESC')
    rows = c.fetchall()
    conn.close()
    return rows

def get_categories():
    conn = get_connection()
    c = conn.cursor()
    c.execute('SELECT name FROM categories')
    rows = c.fetchall()
    conn.close()
    return [row[0] for row in rows]

def add_category(name):
    conn = get_connection()
    c = conn.cursor()
    try:
        c.execute('INSERT INTO categories (name) VALUES (?)', (name,))
        conn.commit()
        success = True
    except sqlite3.IntegrityError:
        success = False
    finally:
        conn.close()
    return success
