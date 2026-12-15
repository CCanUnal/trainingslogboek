class Training:
    def __init__(self, sport_id, datum, duur_minuten, afstand_km=None, opmerking="", id=None):
        self.id = id
        self.sport_id = sport_id
        self.datum = datum
        self.duur_minuten = duur_minuten
        self.afstand_km = afstand_km
        self.opmerking = opmerking

    def __str__(self):
        tekst = f"{self.id}. {self.datum} - {self.duur_minuten} min"
        if self.afstand_km:
            tekst += f" - {self.afstand_km} km"
        if self.opmerking:
            tekst += f" ({self.opmerking})"
        return tekst
