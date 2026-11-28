try:
 tekst = input(str("Geef me je favorite woord: "))
 print(tekst)
except NameError:
 print("Ongeldige invoer.")
 #als je niks invoerd en enter drukt, eindigt de code.