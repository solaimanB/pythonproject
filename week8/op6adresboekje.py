class Klant_adres:
    def __init__(self, klant_naam, adres, huis_nummer):
        self.klant_naam = klant_naam
        self.adres = adres
        self.huis_nummer = huis_nummer
    def __str__(self):
        return f"Naam: {self.klant_naam}|| Adres:  {self.adres}|| Huis nummer: {self.huis_nummer}."