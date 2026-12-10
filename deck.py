import random
from Kaart import Kaart

class deck:
 def __init__(self):
    self.kaarten=[]
    self.maak_deck()
 def maak_deck(self):
    kleuren=["Ruiten","harten","schoppen","klaveren"]
    self.kaarten=[]
    for kleur in kleuren:
        for waarde in range(2,15):
            self.kaarten.append(Kaart(waarde, kleur))
 def schudden(self):
    random.shuffle(self.kaarten)
# stapel=deck()
# stapel.schudden()
#
# kaart1=stapel.kaarten.pop()
# print("eerste kaart:",kaart1)
#
# for kaart in stapel.kaarten:
#     print(kaart)
# print("aantal kaarten:",len(stapel.kaarten))
