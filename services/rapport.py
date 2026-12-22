import csv
import os
from datetime import date

import settings
from data_access import sport_data, training_data


def maak_rapport():
    sporten = {}
    for sport in sport_data.alle_sporten():
        sporten[sport.id] = sport.naam

    if not os.path.exists(settings.RAPPORT_MAP):
        os.makedirs(settings.RAPPORT_MAP)
    bestandsnaam = os.path.join(settings.RAPPORT_MAP, f"trainingen_{date.today()}.csv")

    with open(bestandsnaam, "w", newline="", encoding="utf-8-sig") as bestand:
        writer = csv.writer(bestand, delimiter=";")
        writer.writerow(["id", "datum", "sport", "duur_minuten", "afstand_km", "opmerking"])
        for training in training_data.alle_trainingen():
            writer.writerow([
                training.id,
                training.datum,
                sporten.get(training.sport_id, "?"),
                training.duur_minuten,
                training.afstand_km,
                training.opmerking,
            ])

    return bestandsnaam
