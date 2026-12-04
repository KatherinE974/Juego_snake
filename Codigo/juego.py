#MOVIMIENTOS Y FUNCIONES

import pygame
from serpiente import Serpiente

NEGRO = (25, 25, 25)

class Juego:
    def __init__(self, ventana):
        self.ventana = ventana
        self.ejecutando = True

        self.serpiente = Serpiente()

    def ejecutar(self):

        while self.ejecutando:

            for evento in pygame.event.get():
                if evento.type == pygame.QUIT:
                    self.ejecutando = False

            self.ventana.pantalla.fill(NEGRO)

            self.serpiente.dibujar(
                self.ventana.pantalla
            )

            pygame.display.update()

            self.ventana.reloj.tick(10)

        pygame.quit()