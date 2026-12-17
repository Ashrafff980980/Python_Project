from resultaten_my_SQL import sla_resultaat_op, haal_top_5_op
from speler import speler
from deck import deck

naam=input("Wat is jou naam: ").strip()
while naam=="":
    naam=input("Je moet je naam invullen: ")

while True:
    p1=speler(naam)

    stapel=deck()
    stapel.schudden()

    kaart1=stapel.kaarten.pop()
    heel_deck=True

    while len(stapel.kaarten)>0:
        print("De huidige kaart is:",kaart1)

        while True:
            gok=input("Voer een Hoger of Lager of Gelijk?(H/L/G): ").strip().lower()
            if gok == "h" or gok== "hoger":
                gok = "h"
                break
            if gok == "l" or gok == "lager":
                gok = "l"
                break
            if gok == "g" or gok == "gelijk":
                gok = "g"
                break
            print("je kan alleen maar hoger/lager/gelijk(h/l/g) typen")

        kaart2=stapel.kaarten.pop()
        print("De volgende kaart is:",kaart2)

        goed=False
        if gok=="h":
            if kaart2.waarde > kaart1.waarde:
                goed=True
        elif gok=="l":
            if kaart2.waarde < kaart1.waarde:
                goed=True
        elif gok=="g":
            if kaart2.waarde==kaart1.waarde:
                goed=True
        if goed:
            print("goed gedaan je hebt het goed gegokt")
            p1.punt_erbij()
            p1.toon_score()
            kaart1=kaart2
        elif kaart2.waarde == kaart1.waarde:
            print("Oh is gelijk")
            heel_deck=False
            break
        else:
            print("AHAAHAHAHAH LOSER je hebt fout!")
            heel_deck=False
            break

    if heel_deck:
        print("goedzo je hebt gewonnen je hebt heel deck uitgespeelt")
    else:
        print("game over")
    sla_resultaat_op(p1.naam,p1.score)

    print("\nTop 5 Highscores")
    for plek, (spelernaam, score) in enumerate(haal_top_5_op(), start=1):
        print(f"{plek}. {spelernaam}: {score}")

    while True:
        opnieuw = input(" wil je opnieuw spelen? (ja/nee)").strip().lower()
        if opnieuw == "ja" or opnieuw == "nee":
            break
        print("je hebt keuze alleen uit ja/nee")
    if opnieuw == "ja":
        print("je hebt ja gekozen dus de game wordt voor jou opnieuw opgestart")
    else:
        break