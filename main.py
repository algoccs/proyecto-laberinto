# IMPORTAR LIBRERIA
from pygame import *
from config import *
from random import randint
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

    def shoot(self):
        bala = Bullet(BULLET_IMG, self.rect.centerx + 20, self.rect.top, 10)
        ammo.add(bala)

class Enemy(GameSprite):
    def __init__(self, img:str, cord_x:int, cord_y:int, speed:int=0):
        super().__init__(img, cord_x, cord_y, speed)
        self.move_right = True

    def update(self):
        if self.move_right:
            self.rect.x += self.speed # hasta una coord especifica
            if self.rect.x >= ANCHO - 50:
                self.move_right = False
        else:
            self.rect.x -= self.speed
            if self.rect.x <= 400:
                self.move_right = True

class Wall(GameSprite):
    def __init__(self, img:str, cord_x:int, cord_y:int, wall_width:int, wall_height:int, speed:int=0):
        super().__init__(img, cord_x, cord_y, speed)
        self.width = wall_width
        self.height = wall_height
        self.image = transform.scale(image.load(img), (self.width, self.height)) # surface
        self.rect = self.image.get_rect(topleft=(cord_x, cord_y)) # actualizar

class Bullet(GameSprite):
    def update(self):
        self.rect.x += self.speed
        if self.rect.x >= ANCHO - self.rect.w:
            self.kill()

# OBJETOS
player = Player(PLAYER_IMG, 20, ALTO - 80, 6) # creacion de player
enemy = Enemy(ENEMY_IMG, 400, 200, 5) # creacion de player
goal = GameSprite(ENEMY_IMG, ANCHO-60, ALTO-60) # creacion de player
wall_1 = Wall(WALL_IMG, 100, 400, 300, 30)
wall_2 = Wall(WALL_IMG, 370, 100, 30, 300)
# CONTENEDOR PARA LAS BALAS
ammo = sprite.Group()


# CICLO PRINCIPAL
while run:
    # Validacion y manejo de eventos
    for e in event.get():
        if e.type == QUIT:
            run = False
        if e.type == KEYDOWN:
            if e.key == K_SPACE:
                player.shoot() # CREA UNA BALA Y LA AGREGA AL GRUPO
        if e.type == KEYDOWN:
            if e.key == K_r:
                player.rect.x = 20
                player.rect.y = ALTO -80
                enemy.rect.x, enemy.rect.y = 400, randint(0, ALTO)
                finish = False

    if not finish: # ESTADO DE JUGABILIDAD
        window.fill(COLOR_FONDO)
        wall_1.reset()
        wall_2.reset()

        player.reset() # Pintar al objeto
        player.update() # Metodo de reposicionamiento
        enemy.reset()
        enemy.update()
        goal.reset()
        ammo.update()
        ammo.draw(window)

        if sprite.spritecollide(enemy, ammo, True):
            enemy.rect.x = -1000
            enemy.rect.y = -1000
            window.fill(WHITE)
        # CONDICIONES PARA DERROTA
        if sprite.collide_rect(player, enemy) or sprite.collide_rect(player, wall_1) or sprite.collide_rect(player, wall_2): # True
            gameover = transform.scale(image.load(GAMEOVER_IMG), (ANCHO, ALTO))
            window.blit(gameover, (0, 0))
            finish = True

        # CONDICION PARA VICTORIA
        if sprite.collide_rect(player, goal): # True
            window.fill(BLACK)
            victory = transform.scale(image.load(VICTORY_IMG), (ANCHO, ALTO))
            window.blit(victory, (0, 0))
            finish = True

    display.update()
    reloj.tick(FPS)

quit()