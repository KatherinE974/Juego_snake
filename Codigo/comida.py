#COMIDA DE LA SERPIENTE EN LA VENTANA
#Objetivo: que se visualice la comida en la ventana

import pygame
import random              #instrucción que sirve para generar numeros aleatorios, colocaria la comida en espacios aleatotios      

class Comida:

    def __init__(self):

        self.tamanio = 20
        self.color = (255, 0, 0)
        self.generar()

    def generar(self):

        self.x = random.randint(0,29) * 20             #se movio
        self.y = random.randint(0,19) * 20

    def dibujar(self, ventana):

        pygame.draw.rect(
            ventana,
            self.color,
            (self.x, self.y, self.tamanio, self.tamanio)
        )