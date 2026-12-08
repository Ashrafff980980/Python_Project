class kaart:
    def __init__(self,waarde,kleur):
        self.waarde = waarde
        self.kleur = kleur

    def __str__(self):
        return f'{self.waarde} van {self.kleur}'

    def naam(self,waarde):
        namen={11:"boer",12:"vrouw",13:"heer",14:"Aas"}
        return namen.get(waarde,str(waarde))

kaart1=kaart(14,"Aas van harten")
print(kaart1)
