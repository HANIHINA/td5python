class Rectangle:

    Nrect = 0
    MaxSurface = 0

    
    def __init__(self, largeur, hauteur):
        
        self.__largeur = largeur
        self.__hauteur = hauteur

        
        Rectangle.Nrect += 1

        
        surface = self.__largeur * self.__hauteur

       
        if surface > Rectangle.MaxSurface:
            Rectangle.MaxSurface = surface

    
    def surface(self):
        return self.__largeur * self.__hauteur

    
    def __repr__(self):
        return f"Rectangle({self.__largeur}, {self.__hauteur})"


    def __str__(self):
        return f"Largeur: {self.__largeur}, Hauteur: {self.__hauteur}, Surface: {self.surface()}"


    @classmethod
    def getNrect(cls):
        return cls.Nrect

    @classmethod
    def getMaxSurface(cls):
        return cls.MaxSurface


    @staticmethod
    def plus_grand(r1, r2):
        if r1.surface() > r2.surface():
            return r1
        else:
            return r2