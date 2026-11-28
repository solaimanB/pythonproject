def valideer_getal():
 while True:
  try:
   getal = int(input("Geef een getal tussen de 1 en de 10: "))
   if getal < 1 or getal > 10:
     print("Het getal moet tussen de 1 en de 10 liggen.")
     continue

   print(f"goed getal {getal}")
   break

  except ValueError:
   print("Dat is geen geldig getal.")
valideer_getal()