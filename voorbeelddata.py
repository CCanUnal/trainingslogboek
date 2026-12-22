# vult een lege database met voorbeeldgegevens: python voorbeelddata.py
from data_access import sport_data, training_data
from data_access.database import maak_tabellen
from domein.sport import Sport
from domein.training import Training


def vul_database():
    maak_tabellen()
    if len(sport_data.alle_sporten()) > 0:
        print("De database bevat al gegevens.")
        return

    lopen = Sport("Lopen", "Cardio")
    fietsen = Sport("Fietsen", "Cardio")
    zwemmen = Sport("Zwemmen", "Cardio")
    fitness = Sport("Fitness", "Kracht")
    for sport in [lopen, fietsen, zwemmen, fitness]:
        sport_data.voeg_sport_toe(sport)

    trainingen = [
        Training(lopen.id, "2026-12-01", 35, 6.2, "rustig tempo"),
        Training(fitness.id, "2026-12-02", 60, None, "borst en armen"),
        Training(fietsen.id, "2026-12-04", 90, 42.5, "met wind tegen"),
        Training(zwemmen.id, "2026-12-05", 45, 1.8, "baantjes"),
        Training(lopen.id, "2026-12-07", 50, 9.0, "intervallen"),
        Training(fitness.id, "2026-12-09", 55, None, "benen"),
        Training(lopen.id, "2026-12-12", 40, 7.1, ""),
        Training(fietsen.id, "2026-12-14", 120, 55.0, "lange rit"),
        Training(zwemmen.id, "2026-12-16", 40, 1.5, "techniek"),
        Training(fitness.id, "2026-12-18", 60, None, "rug en schouders"),
    ]
    for training in trainingen:
        training_data.voeg_training_toe(training)

    print(f"{len(trainingen)} trainingen toegevoegd.")


if __name__ == '__main__':
    vul_database()
