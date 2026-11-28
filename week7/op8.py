#ik voorspel dat het nogsteeds een foutmelding zou geven omdat het nogsteeds deels een woord is.
try:
 getal = int(input("Geef een getal: "))
except ValueError:
 print("Ongeldig getal")
print(getal)
#mijn voorspelling klopte!