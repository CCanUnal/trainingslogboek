# Startpunt van de applicatie: python main.py
from data_access.database import maak_tabellen


def main():
    maak_tabellen()
    print("Welkom in je trainingslogboek!")


if __name__ == '__main__':
    main()
