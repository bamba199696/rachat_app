import sqlite3

def connect():

    return sqlite3.connect("simulations.db")


def init_db():

    conn = connect()

    conn.execute("""
    CREATE TABLE IF NOT EXISTS simulations(
        id INTEGER PRIMARY KEY,
        capital REAL,
        taux REAL,
        duree INTEGER
    )
    """)

    conn.commit()