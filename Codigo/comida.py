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
        self.posicion = (                #tupla
            random.randint(0,29) * 20,
            random.randint(0,19) * 20
        )
        self.x = self.posicion[0]         #llamado de la tupla
        self.y = self.posicion[1]

    def dibujar(self, ventana):

        pygame.draw.circle(         #redondo, para que parezca mas a una fruta
            ventana,
            self.color,
            (
                self.x + 10,
                self.y + 10
            ),
            10
        )