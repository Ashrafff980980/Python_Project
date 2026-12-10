from speler import speler
from deck import deck

naam=input("wat is jou naam:")
# p1=speler(naam)

stapel=deck()
stapel.schudden()

kaart1=stapel.kaarten.pop()
print("eerste kaart:",kaart1)

gok=input("Hoger of lager?")