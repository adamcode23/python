import pygame
from projectile import Projectile   
#creer une prmiere classe qui va representer notre joueur 
class Player(pygame.sprite.Sprite):
    def __init__(self):#ca permet de inisialycer et garcher les caracteristique par defaux de notre joueur
        super().__init__()#ca permet de charger les caracteristique de la super classe qui est sprite donc ca dit que c'est un sprite donc faut le charger
        self.health = 100 # vie du joueur
        self.max_health = 100 # vie max du joueur
        self.attack = 10 # degat du joueur
        self.velocity = 1 # vitesse du joueur
        self.all_projectiles = pygame.sprite.Group() # groupe de projectile du joueur
        self.image = pygame.image.load("jeu/player.png") # image du joueur
        self.rect = self.image.get_rect() # rectangle de l'image du joueur pour pouvoir le deplacer et cest sa hitbox
        self.rect.x = 400 # position x du joueur
        self.rect.y = 500 # position y du joueur
    def launch_projectile(self): # fonction pour lancer un projectile
        # creer une instance de la classe projectile
        self.all_projectiles.add(Projectile()) # ajouter le projectile au groupe de projectile du joueur
    def move_right(self):
        self.rect.x += self.velocity
    def move_left(self):
        self.rect.x -= self.velocity