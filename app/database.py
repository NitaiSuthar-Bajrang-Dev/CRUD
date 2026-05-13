import sqlite3

class Database:
    def __init__(self):
        self.conn = sqlite3.connect("app.db")
        self.cursor = self.conn.cursor()
        self.create_table()

    def create_table(self):
        self.cursor.execute("""
            CREATE TABLE IF NOT EXISTS users (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                name TEXT,
                age INTEGER,
                email TEXT
            )
        """)
        self.conn.commit()

    def fetch_all(self):
        self.cursor.execute("SELECT * FROM users")
        return self.cursor.fetchall()

    def insert(self, name, age, email):
        self.cursor.execute(
            "INSERT INTO users (name, age, email) VALUES (?, ?, ?)",
            (name, age, email)
        )
        self.conn.commit()

    def update(self, id, name, age, email):
        self.cursor.execute("""
            UPDATE users
            SET name=?, age=?, email=?
            WHERE id=?
        """, (name, age, email, id))
        self.conn.commit()

    def delete(self, id):
        self.cursor.execute("DELETE FROM users WHERE id=?", (id,))
        self.conn.commit()