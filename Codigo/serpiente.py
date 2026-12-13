#DISEÑO Y FUNCIONES DE LA SRPIENTE 

import pygame

class Serpiente:
    #caracteristicas de la serpiente
    def __init__(self):
        self.cuerpo = [    #esta es una lista, pequeña, pero lo es
            [300,200]
        ]
        self.velocidad_x = 20        
        self.velocidad_y = 0        
        self.tamanio = 20                    
        self.color = (111, 78, 55)           #color café de la serpiente


    #movimiento de la serpiente en la ventana
    def mover(self):

        cabeza_x = self.cuerpo[0][0] + self.velocidad_x            #estamos llamando a la lista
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
            #ponerle ojitos
            cabeza = self.cuerpo[0]

            pygame.draw.circle(
                ventana,
                (255,255,255),
                (cabeza[0] + 6, cabeza[1] + 6),
                2
            )

            pygame.draw.circle(
                ventana,
                (255,255,255),
                (cabeza[0] + 14, cabeza[1] + 6),
                2
            )