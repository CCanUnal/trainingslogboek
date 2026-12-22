from datetime import date, datetime

from data_access import sport_data, training_data
from domein.sport import Sport
from domein.training import Training
from services.rapport import maak_rapport


def toon_menu():
    print()
    print("===== Trainingslogboek =====")
    print("1. Toon alle sporten")
    print("2. Toon alle trainingen")
    print("3. Toon trainingen van een sport")
    print("4. Sport toevoegen")
    print("5. Sport wijzigen")
    print("6. Training toevoegen")
    print("7. Training wijzigen")
    print("8. Rapport maken (CSV)")
    print("0. Stoppen")


def vraag_getal(vraag):
    while True:
        try:
            return int(input(vraag))
        except ValueError:
            print("Geef een geheel getal in.")


def vraag_afstand(vraag):
    while True:
        antwoord = input(vraag).replace(",", ".")
        if antwoord == "":
            return None
        try:
            return float(antwoord)
        except ValueError:
            print("Geef een getal in, of laat leeg.")


def vraag_datum(vraag):
    while True:
        antwoord = input(vraag)
        if antwoord == "":
            return date.today().strftime("%Y-%m-%d")
        try:
            datetime.strptime(antwoord, "%Y-%m-%d")
            return antwoord
        except ValueError:
            print("Gebruik het formaat JJJJ-MM-DD.")


def kies_sport():
    toon_sporten()
    sport = sport_data.zoek_sport(vraag_getal("Nummer van de sport: "))
    if sport is None:
        print("Deze sport bestaat niet.")
    return sport


def toon_sporten():
    sporten = sport_data.alle_sporten()
    if len(sporten) == 0:
        print("Er zijn nog geen sporten.")
    for sport in sporten:
        print(sport)


def toon_trainingen(trainingen):
    if len(trainingen) == 0:
        print("Geen trainingen gevonden.")
    for training in trainingen:
        print(training)


def sport_toevoegen():
    naam = input("Naam van de sport: ")
    categorie = input("Categorie (bv. Cardio, Kracht): ")
    sport = Sport(naam, categorie)
    sport_data.voeg_sport_toe(sport)
    print(f"Toegevoegd: {sport}")


def sport_wijzigen():
    sport = kies_sport()
    if sport is None:
        return
    # leeg laten = oude waarde houden
    sport.naam = input(f"Naam [{sport.naam}]: ") or sport.naam
    sport.categorie = input(f"Categorie [{sport.categorie}]: ") or sport.categorie
    sport_data.wijzig_sport(sport)
    print(f"Gewijzigd: {sport}")


def training_toevoegen():
    sport = kies_sport()
    if sport is None:
        return
    datum = vraag_datum("Datum (JJJJ-MM-DD, leeg = vandaag): ")
    duur = vraag_getal("Duur in minuten: ")
    afstand = vraag_afstand("Afstand in km (leeg = geen): ")
    opmerking = input("Opmerking: ")
    training = Training(sport.id, datum, duur, afstand, opmerking)
    training_data.voeg_training_toe(training)
    print(f"Toegevoegd: {training}")


def training_wijzigen():
    toon_trainingen(training_data.alle_trainingen())
    training = training_data.zoek_training(vraag_getal("Nummer van de training: "))
    if training is None:
        print("Deze training bestaat niet.")
        return
    print(f"Huidige gegevens: {training}")
    training.duur_minuten = vraag_getal("Nieuwe duur in minuten: ")
    training.afstand_km = vraag_afstand("Nieuwe afstand in km (leeg = geen): ")
    training.opmerking = input("Nieuwe opmerking: ")
    training_data.wijzig_training(training)
    print(f"Gewijzigd: {training}")


def start():
    while True:
        toon_menu()
        keuze = input("Je keuze: ")
        if keuze == "1":
            toon_sporten()
        elif keuze == "2":
            toon_trainingen(training_data.alle_trainingen())
        elif keuze == "3":
            sport = kies_sport()
            if sport is not None:
                toon_trainingen(training_data.trainingen_van_sport(sport.id))
        elif keuze == "4":
            sport_toevoegen()
        elif keuze == "5":
            sport_wijzigen()
        elif keuze == "6":
            training_toevoegen()
        elif keuze == "7":
            training_wijzigen()
        elif keuze == "8":
            print(f"Rapport opgeslagen in {maak_rapport()}")
        elif keuze == "0":
            print("Tot de volgende training!")
            break
        else:
            print("Ongeldige keuze.")
