from op6adresboekje import Klant_adres

def adres_lijst():
 return [
     Klant_adres("Sophie de Jong", "Kerkstraat", 12),
     Klant_adres("Daan Bakker", "Dorpsstraat", 45),
     Klant_adres("Emma Visser", "Molendijk", 8),
     Klant_adres("Lucas Jansen", "Burgemeester van de Boschstraat", 104),
     Klant_adres("Milou Mulder", "Stationstraat", 3),
 ]
if __name__ == "__main__":
 klanten_adres = adres_lijst()
 for adres in klanten_adres:
    print(adres)