# import sqlite3

# def init_db():
#     conn = sqlite3.connect("database/users.db")
#     cursor = conn.cursor()

#     cursor.execute("""
#     CREATE TABLE IF NOT EXISTS users(
#         id INTEGER PRIMARY KEY AUTOINCREMENT,
#         username TEXT UNIQUE,
#         email TEXT UNIQUE,
#         password TEXT
#     )
#     """)

#     conn.commit()
#     conn.close()

import sqlite3
import os

def init_db():
    os.makedirs("database", exist_ok=True)

    conn = sqlite3.connect("database/users.db")
    cursor = conn.cursor()

    cursor.execute("""
    CREATE TABLE IF NOT EXISTS users(
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        username TEXT UNIQUE,
        email TEXT UNIQUE,
        password TEXT
    )
    """)

    conn.commit()
    conn.close()