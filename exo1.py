import math

class Point3D:
    def __init__(self, x, y, z):
        self.x = x
        self.y = y
        self.z = z

    def afficher(self):
        print(f"Point({self.x}, {self.y}, {self.z})")

    def deplacer(self, dx, dy, dz):
        self.x += dx
        self.y += dy
        self.z += dz

    def distance(self, autre_point):
        return math.sqrt(
            (self.x - autre_point.x) ** 2 +
            (self.y - autre_point.y) ** 2 +
            (self.z - autre_point.z) ** 2
        )


#  criação dos objetos
a3D = Point3D(1, 2, 3)
b3D = Point3D(4, 5, 6)

#  mostrar pontos
a3D.afficher()
b3D.afficher()

#  mover pontos
a3D.deplacer(1, 1, 1)
b3D.deplacer(-1, -1, -1)

print("Depois de mover:")
a3D.afficher()
b3D.afficher()

#  calcular distância
dist = a3D.distance(b3D)
print("Distância:", dist)