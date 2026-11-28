class Klant:
    def __init__(self, klant_id, naam, nummer):
        self.klant_id = klant_id
        self.naam = naam
        self.nummer = nummer
    def __str__(self):
        return f"{self.klant_id} {self.naam} {self.nummer}"