from op4 import Klant
def lijst():
  return [
     Klant(1, "jan", "06123456789"),
     Klant(2, "kees", "06123456788"),
     Klant(3, "piet", "06123986788"),
     Klant(4, "Ashraf", "06563456788"),
     Klant(5, "Wouter", "06123346788"),
  ]
if __name__ == "__main__":
 klanten = lijst()

 for klant in klanten:
  print(klant)
#dit zorgt ervoor dat de code alleen word uitgevoerd als we dit bestand draaien
#en niet wanneer het van uit een ander bestand word geïmporteerd