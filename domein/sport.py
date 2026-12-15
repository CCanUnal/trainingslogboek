class Sport:
    def __init__(self, naam, categorie, id=None):
        self.id = id
        self.naam = naam
        self.categorie = categorie

    def __str__(self):
        return f"{self.id}. {self.naam} ({self.categorie})"
