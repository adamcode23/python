import pygame
#definir la classe qui va gerer les projectiles de notre joueur
class Projectile(pygame.sprite.Sprite):
    # definir le constructeur de cette classe
    def __init__(self):
        super().__init__()
        self.velocity = 5
        self.image = pygame.image.load("jeu/projectile.png")
        self.image = pygame.transform.scale(self.image, (50, 50))
        self.rect = self.image.get_rect()  
        self.rect.x = 150
        self.rect.y = 150