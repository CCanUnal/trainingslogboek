# Trainingslogboek

Een command line applicatie om je sporttrainingen bij te houden in een SQLite-database.

## Doel

Ik sport geregeld (lopen, fietsen, zwemmen, fitness) en wil op één plaats bijhouden wanneer ik getraind heb, hoe lang en hoeveel kilometer. Met dit tooltje bekijk je je trainingen in de terminal, voeg je nieuwe trainingen toe, pas je ze aan en exporteer je alles naar een CSV-bestand dat je in Excel kan openen.

## Functionaliteiten

- Alle sporten tonen
- Alle trainingen tonen
- Trainingen van één sport opzoeken
- Een sport toevoegen of wijzigen
- Een training toevoegen of wijzigen
- Een rapport van alle trainingen exporteren naar CSV (scheidingsteken `;`)
- Een lege database vullen met voorbeeldgegevens

## Structuur van het project

```
trainingslogboek/
├── main.py                 startpunt van de applicatie
├── voorbeelddata.py        vult de database met voorbeeldgegevens
├── settings_voorbeeld.py   voorbeeld van het instellingsbestand
├── requirements.txt
├── ui/                     menu en invoer via de terminal
├── services/               rapport naar CSV
├── data_access/            alle SQL-queries (SQLite)
└── domein/                 domeinklassen Sport en Training
```

## Database

De database bestaat uit twee tabellen:

**sporten**

| kolom     | type    |
|-----------|---------|
| id        | INTEGER (primary key) |
| naam      | TEXT    |
| categorie | TEXT    |

**trainingen**

| kolom        | type    |
|--------------|---------|
| id           | INTEGER (primary key) |
| sport_id     | INTEGER (foreign key naar sporten.id) |
| datum        | TEXT (JJJJ-MM-DD) |
| duur_minuten | INTEGER |
| afstand_km   | REAL (mag leeg zijn) |
| opmerking    | TEXT    |

De tabellen worden automatisch aangemaakt bij het starten als ze nog niet bestaan.

## Installatie

1. Kloon de repository:
   ```
   git clone https://github.com/CCanUnal/trainingslogboek.git
   cd trainingslogboek
   ```
2. Maak een virtuele omgeving en activeer ze:
   ```
   python -m venv .venv
   .venv\Scripts\activate        (Windows)
   source .venv/bin/activate     (Mac/Linux)
   ```
3. Installeer de packages:
   ```
   pip install -r requirements.txt
   ```
   De applicatie gebruikt enkel standaardmodules van Python (`sqlite3`, `csv`, `os`, `datetime`), dus requirements.txt is leeg.

## Instellingsbestand

De instellingen staan in `settings.py`. Dit bestand zit niet in git. Kopieer het voorbeeld en pas het aan:

```
copy settings_voorbeeld.py settings.py     (Windows)
cp settings_voorbeeld.py settings.py       (Mac/Linux)
```

Opbouw van `settings.py`:

```python
# locatie van de SQLite-database
DATABASE = "trainingen.db"

# map waarin de csv-rapporten bewaard worden
RAPPORT_MAP = "rapporten"
```

- `DATABASE`: pad naar het databasebestand. Een relatief pad is relatief ten opzichte van de map waarin je de applicatie start.
- `RAPPORT_MAP`: map waarin de CSV-rapporten komen. Die wordt aangemaakt als ze niet bestaat.

## Voorbeelddatabase

Er zijn twee mogelijkheden:

- Plaats de meegeleverde voorbeelddatabase `trainingen.db` in de hoofdmap van het project (of op de plaats die je in `DATABASE` opgeeft).
- Of maak ze zelf aan met:
  ```
  python voorbeelddata.py
  ```
  Dit vult een lege database met 4 sporten en 10 trainingen.

## Starten

Start de applicatie vanuit de hoofdmap van het project:

```
python main.py
```

Kies een optie in het menu door het nummer in te typen. Met `0` stop je de applicatie. Rapporten verschijnen in de map `rapporten` als `trainingen_JJJJ-MM-DD.csv`.
