from op6adresboekje import Klant_adres

def adres_lijst():
    return [
        Klant_adres("Sophie de Jong", "Kerkstraat", 12),
        Klant_adres("Daan Bakker", "Dorpsstraat", 45),
        Klant_adres("Emma Visser", "Molendijk", 8),
        Klant_adres("Lucas Jansen", "Burgemeester van de Boschstraat", 104),
        Klant_adres("Milou Mulder", "Stationstraat", 3),
    ]

klanten = adres_lijst()

while True:
    print("\n1. Toevoegen | 2. Bekijken | 3. Stoppen")
    keuze = input("Keuze: ")

    if keuze == "1":
        naam = input("Naam: ")
        straat = input("Straat: ")
        huis_nummer = int(input("Huisnummer: "))
        klanten.append(Klant_adres(naam, straat, huis_nummer))
    elif keuze == "2":
        for klant in klanten:
            print(klant)
    elif keuze == "3":
        break

if __name__ == "__main__":
    for adres in klanten:
        print(adres)