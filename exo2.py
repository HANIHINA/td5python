
class Employe:
    def __init__(self, nom):
        self.nom = nom

    def travailler(self):
        print(self.nom + " travaille.")


class Instructeur:
    def enseigner(self):
        print(self.nom + " enseigne.")



class Formateur(Employe, Instructeur):
    pass



formateur1 = Formateur("Samba")

formateur1.travailler()
formateur1.enseigner()