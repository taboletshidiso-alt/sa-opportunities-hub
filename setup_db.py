import sqlite3

conn = sqlite3.connect("database.db")

cursor = conn.cursor()

# USERS TABLE
cursor.execute("""
CREATE TABLE IF NOT EXISTS users (

    id INTEGER PRIMARY KEY AUTOINCREMENT,

    username TEXT UNIQUE NOT NULL,
    password TEXT NOT NULL
)
""")


# OPPORTUNITIES TABLE
cursor.execute("""
CREATE TABLE IF NOT EXISTS opportunities (

    id INTEGER PRIMARY KEY AUTOINCREMENT,

    title TEXT NOT NULL,
    company TEXT NOT NULL,
    description TEXT NOT NULL,
    deadline TEXT NOT NULL,
    category TEXT NOT NULL,

    user_id INTEGER,

    FOREIGN KEY(user_id) REFERENCES users(id)
)
""")

conn.commit()
conn.close()

print("Database setup complete!")