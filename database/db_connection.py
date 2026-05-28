import sqlite3

def connect_db():
    con=sqlite3.connect('database/resumetracker.db')
    print("Database connected successfully")
    return con
connect_db()

