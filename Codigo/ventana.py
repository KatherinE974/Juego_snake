#PRINCIPIO DEL JUEGO
#OBJETIVO: mostrar una ventana en la cual poder jugar

import pygame

ANCHO = 600
ALTO = 400

NEGRO = (25, 25, 25)         #color de fondo

#molde/diseño de la ventana
class Ventana:
    def __init__(self):
        pygame.init()

        self.pantalla = pygame.display.set_mode((ANCHO, ALTO))
        pygame.display.set_caption("Snake Game")

        self.reloj = pygame.time.Clock()
