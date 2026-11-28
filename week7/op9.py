getallen = [12, 14, 16, 18]
totaal = 0

for i in getallen:
    try:
        totaal += getallen
    except ValueError:
        print("Er ging iets mis.")

print("Totaal:", totaal)
#ik vroeg gemini om mij een code te geven met de bug van op9 zodat ik hem kan oplossen