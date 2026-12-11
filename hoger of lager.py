from speler import speler
from deck import deck

naam=input("Wat is jou naam:")
P1=speler(naam)

stapel=deck()
stapel.schudden()

kaart1=stapel.kaarten.pop()
print("eerste kaart:",kaart1)

gok=input("Hoger of Lager?(H/L/G)").strip().lower()

kaart2=stapel.kaarten.pop()
print("tweede kaart:",kaart2)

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
    P1.punt_erbij()
elif kaart2.waarde == kaart1.waarde:
    print("Oh is gelijk")
else:
    print("AHAAHAHAHAH LOSER je hebt fout!")

P1.toon_score()