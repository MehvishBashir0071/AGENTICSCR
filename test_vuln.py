import sqlite3

def get_user(username: str):
    conn = sqlite3.connect("users.db")
    cursor = conn.cursor()
    # Intentional SQL Injection for AgenticSCR test
    query = f"SELECT * FROM users WHERE username = '{username}'"
    cursor.execute(query)
    return cursor.fetchall()