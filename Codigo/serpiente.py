#DISEÑO Y FUNCIONES DE LA SRPIENTE 

import pygame

class Serpiente:
    #caracteristicas de la serpiente
    def __init__(self):
        self.x = 300
        self.y = 200
        self.tamanio = 20                    
        self.color = (111, 78, 55)           #color café de la serpiente

    #mostrar o dibujar a la serpiente en nuestra ventana
    def dibujar(self, ventana):
        pygame.draw.rect(
            ventana,
            self.color,
            (self.x, self.y, self.tamanio, self.tamanio)
        )