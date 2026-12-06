class Pizza:
    def __init__(self, taille, garniture):
        self.taille = taille
        self.garniture = garniture
    def gout(self):
        print("cest bon")

margarita = Pizza(taille="Moyenne", garniture="Tomate et fromage")
Pizza.gout(margarita)