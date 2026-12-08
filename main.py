# import pygame
from pygame import *
init()

# CONSTANTES
ANCHO, ALTO = 640, 480
FPS = 60
ROJO = (255, 0, 0)
VERDE = (0, 255, 0)
NEGRO = (0, 0, 0)
BLANCO = (255, 255, 255)
COLOR_FONDO = (30, 201, 107)
PLAYER_IMG = 'pacman.png'

screen = display.set_mode((ANCHO, ALTO))
display.set_caption('Demo Pygame')
# gestor de fotogramas (cliclos por segundo)
clock = time.Clock()


class Character(sprite.Sprite):
    def __init__(self, sprite_img:str, cor_x:int, cor_y:int, speed:int=0):
        super().__init__()
        self.image = transform.scale(image.load(sprite_img), (50, 50))
        self.rect = self.image.get_rect() # crea un rectangulo
        self.rect.x = cor_x
        self.rect.y = cor_y
        self.speed = speed

    def reset(self):
        screen.blit(self.image, (self.rect.x, self.rect.y)) # dibujar

class Player(Character):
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

    

class Enemy(Character):
    pass # Que hace?

# INSTANCIAS (objetos)
player = Player(PLAYER_IMG, 200, 200, 5) # INSTANCE
enemy = Character(PLAYER_IMG, 200, 400, 5)
goal = Character(PLAYER_IMG, 200, 400) 


run = True # ESTADO INICIAL
while run:
    for e in event.get():
        if e.type == QUIT:
            run = False


    screen.fill(COLOR_FONDO)
    player.reset()
    player.update()
    enemy.reset()

    display.update()
    clock.tick(FPS)

quit()

