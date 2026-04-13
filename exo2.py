class Produit:
    def __init__(self, nom, prix, description):
        self.nom = nom
        self.prix = prix
        self.description = description

    def afficher(self):
        print(f"Nom: {self.nom}")
        print(f"Prix: {self.prix}")
        print(f"Description: {self.description}")

    def modifier_prix(self, nouveau_prix):
        self.prix = nouveau_prix

    def modifier_description(self, nouvelle_description):
        self.description = nouvelle_description


#  criação do produto
p1 = Produit("Téléphone", 150000, "Bon téléphone")

#  mostrar
print("Avant modification:")
p1.afficher()

#  modificar
p1.modifier_prix(180000)
p1.modifier_description("Très bon téléphone avec caméra HD")

#  verificar
print("\nAprès modification:")
p1.afficher()