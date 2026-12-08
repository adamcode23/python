import pygame
pygame.init()
#creer une seconde classe qui va representer notre jeu
#creer une prmiere classe qui va representer notre joueur 
class Player(pygame.sprite.Sprite):
    def __init__(self):#ca permet de inisialycer et garcher les caracteristique par defaux de notre joueur
        super().__init__()#ca permet de charger les caracteristique de la super classe qui est sprite donc ca dit que c'est un sprite donc faut le charger
        self.health = 100 # vie du joueur
        self.max_health = 100 # vie max du joueur
        self.attack = 10 # degat du joueur
        self.velocity = 5 # vitesse du joueur
        self.image = pygame.image.load("jeu/player.png") # image du joueur
        self.rect = self.image.get_rect() # rectangle de l'image du joueur pour pouvoir le deplacer et cest sa hitbox
        self.rect.x = 400 # position x du joueur
        self.rect.y = 500 # position y du joueur
#generer la fenetre de notre jeu
pygame.display.set_caption("comet fall game")
screen = pygame.display.set_mode((1080, 720))
#importer de charger l'arriere plan de notre jeu
background = pygame.image.load("jeu/bg.jpg")

#charger notre joueur 
player = Player()

running = True
#boucle tant que cette condition est vrai
while running:
    #appliquer l'arriere plan de notre jeu
    screen.blit(background, (0, -200))
    #appliquer l'image de mon joueur
    screen.blit(player.image, player.rect)
    #mettre a jour l'ecran
    pygame.display.flip()


    #si le joueur ferme la fenetre
    for event in pygame.event.get():
        #que l'evenement est fermeture de fenetre
        if event.type == pygame.QUIT:
            running = False
            pygame.quit()