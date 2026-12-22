from data_access.database import maak_tabellen
from ui.menu import start


def main():
    maak_tabellen()
    start()


if __name__ == '__main__':
    main()
