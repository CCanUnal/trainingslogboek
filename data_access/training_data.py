import sqlite3

import settings
from domein.training import Training

KOLOMMEN = "id, sport_id, datum, duur_minuten, afstand_km, opmerking"


def maak_training(row):
    return Training(row[1], row[2], row[3], row[4], row[5], row[0])


def alle_trainingen():
    with sqlite3.connect(settings.DATABASE) as dbconnectie:
        mijncursor = dbconnectie.cursor()
        mijncursor.execute(f"SELECT {KOLOMMEN} FROM trainingen ORDER BY datum")
        rows = mijncursor.fetchall()

    trainingen = []
    for row in rows:
        trainingen.append(maak_training(row))
    return trainingen


def trainingen_van_sport(sport_id):
    with sqlite3.connect(settings.DATABASE) as dbconnectie:
        mijncursor = dbconnectie.cursor()
        mijncursor.execute(f"SELECT {KOLOMMEN} FROM trainingen WHERE sport_id = ? ORDER BY datum", (sport_id,))
        rows = mijncursor.fetchall()

    trainingen = []
    for row in rows:
        trainingen.append(maak_training(row))
    return trainingen


def zoek_training(training_id):
    with sqlite3.connect(settings.DATABASE) as dbconnectie:
        mijncursor = dbconnectie.cursor()
        mijncursor.execute(f"SELECT {KOLOMMEN} FROM trainingen WHERE id = ?", (training_id,))
        row = mijncursor.fetchone()

    if row is None:
        return None
    return maak_training(row)
