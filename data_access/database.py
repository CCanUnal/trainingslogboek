import sqlite3

import settings


def maak_tabellen():
    with sqlite3.connect(settings.DATABASE) as dbconnectie:
        mijncursor = dbconnectie.cursor()
        mijncursor.execute("""
            CREATE TABLE IF NOT EXISTS sporten (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                naam TEXT NOT NULL,
                categorie TEXT NOT NULL
            )
        """)
        mijncursor.execute("""
            CREATE TABLE IF NOT EXISTS trainingen (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                sport_id INTEGER NOT NULL,
                datum TEXT NOT NULL,
                duur_minuten INTEGER NOT NULL,
                afstand_km REAL,
                opmerking TEXT,
                FOREIGN KEY (sport_id) REFERENCES sporten (id)
            )
        """)
        dbconnectie.commit()
