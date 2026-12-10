
class speler:
    def __init__(self, naam):
        if naam == "":
            self.naam = "Speler 1"
        else:
            self.naam = naam
        self.score = 0
    def punt_erbij(self):
        self.score +=1
    def toon_score (self):
        print(f"{self.naam} heeft score {self.score} punten (en)")

# naam=input("wat is jou naam:")
# speler=speler(naam)
# speler.punt_erbij()
# speler.toon_score()