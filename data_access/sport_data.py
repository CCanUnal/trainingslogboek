import sqlite3

import settings
from domein.sport import Sport


def alle_sporten():
    with sqlite3.connect(settings.DATABASE) as dbconnectie:
        mijncursor = dbconnectie.cursor()
        mijncursor.execute("SELECT id, naam, categorie FROM sporten ORDER BY naam")
        rows = mijncursor.fetchall()

    sporten = []
    for row in rows:
        sporten.append(Sport(row[1], row[2], row[0]))
    return sporten


def zoek_sport(sport_id):
    with sqlite3.connect(settings.DATABASE) as dbconnectie:
        mijncursor = dbconnectie.cursor()
        mijncursor.execute("SELECT id, naam, categorie FROM sporten WHERE id = ?", (sport_id,))
        row = mijncursor.fetchone()

    if row is None:
        return None
    return Sport(row[1], row[2], row[0])


def voeg_sport_toe(sport):
    with sqlite3.connect(settings.DATABASE) as dbconnectie:
        mijncursor = dbconnectie.cursor()
        mijncursor.execute("INSERT INTO sporten (naam, categorie) VALUES (?, ?)", (sport.naam, sport.categorie))
        dbconnectie.commit()
        sport.id = mijncursor.lastrowid


def wijzig_sport(sport):
    with sqlite3.connect(settings.DATABASE) as dbconnectie:
        mijncursor = dbconnectie.cursor()
        mijncursor.execute("UPDATE sporten SET naam = ?, categorie = ? WHERE id = ?", (sport.naam, sport.categorie, sport.id))
        dbconnectie.commit()
