#DISEÑO Y FUNCIONES DE LA SRPIENTE 

import pygame

class Serpiente:
    #caracteristicas de la serpiente
    def __init__(self):
        self.cuerpo = [    #cambio de self.x y y
            [300,200]
        ]
        self.velocidad_x = 20        #avance2
        self.velocidad_y = 0        #avance2
        self.tamanio = 20                    
        self.color = (111, 78, 55)           #color café de la serpiente

    #avance 2
    #movimiento de la serpiente en la ventana
    def mover(self):

        cabeza_x = self.cuerpo[0][0] + self.velocidad_x
        cabeza_y = self.cuerpo[0][1] + self.velocidad_y

        nueva_cabeza = [cabeza_x, cabeza_y]

        self.cuerpo.insert(0, nueva_cabeza)

        self.cuerpo.pop()

    def crecer(self):

        cola = self.cuerpo[-1].copy()

        self.cuerpo.append(cola)

    #mostrar o dibujar a la serpiente en nuestra ventana
    def dibujar(self, ventana):

        for segmento in self.cuerpo:     

            pygame.draw.rect(
                ventana,
                self.color,
                (
                    segmento[0],
                    segmento[1],              #cambio
                    self.tamanio,
                    self.tamanio
                )
            )