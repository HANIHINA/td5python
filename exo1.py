class Animal:
    def __init__(self, nom, age):
        self.nom = nom
        self.age = age

    def se_deplacer(self):
        print(self.nom + " se déplace.")



class Chien(Animal):
    def aboyer(self):
        print(self.nom + " aboie.")

chien1 = Chien("Rex", 5)


chien1.se_deplacer()
chien1.aboyer()