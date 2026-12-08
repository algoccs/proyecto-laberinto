# IMPORTAR LIBRERIA
from pygame import *
from config import *
init()

# Creacion de la pantalla
window = display.set_mode((ANCHO, ALTO))
display.set_caption(TITULO)
reloj = time.Clock()


# CLASE PADRE
class GameSprite(sprite.Sprite):
    def __init__(self, img:str, cord_x:int, cord_y:int, speed:int=0):
        super().__init__()
        self.image = transform.scale(image.load(img), (60, 60)) # surface
        self.rect = self.image.get_rect()
        self.rect.x = cord_x # coordenada x
        self.rect.y = cord_y # coordenada y
        self.speed = speed
    
    def reset(self):
        window.blit(self.image, (self.rect.x, self.rect.y))

class Player(GameSprite):
    def update(self):
        keys = key.get_pressed()
        if keys[K_d] and self.rect.x < ANCHO - self.rect.width:
            self.rect.x += self.speed
        if keys[K_a] and self.rect.x >= 0:
            self.rect.x -= self.speed
        if keys[K_w] and self.rect.y >= 0:
            self.rect.y -= self.speed
        if keys[K_s] and self.rect.y < ALTO - self.rect.height:
            self.rect.y += self.speed

# OBJETOS
player = Player(PLAYER_IMG, 100, 100, 3) # creacion de player
enemy = GameSprite(ENEMY_IMG, 500, 100, 3) # creacion de player
goal = GameSprite(ENEMY_IMG, ANCHO-60, ALTO-60) # creacion de player

# CICLO PRINCIPAL
while run:
    # Validacion y manejo de eventos
    for e in event.get():
        if e.type == QUIT:
            run = False
        if e.type == KEYDOWN:
            if e.key == K_SPACE:
                print('Hola!')

    window.fill(COLOR_FONDO)

    player.reset() # Pintar al objeto
    player.update() # Metodo de reposicionamiento
    enemy.reset()
    goal.reset()

    display.update()
    reloj.tick(FPS)

quit()
