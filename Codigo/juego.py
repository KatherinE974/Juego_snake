#MOVIMIENTOS Y FUNCIONES

import pygame
from serpiente import Serpiente
from comida import Comida           #avance 2

NEGRO = (25, 25, 25)

class Juego:
    def __init__(self, ventana):
        self.ventana = ventana
        self.ejecutando = True
        self.iniciado = False                 #avance2
        self.game_over = False
        self.serpiente = Serpiente()
        self.comida = Comida()                #avance 2
        self.puntos = 0
        self.fuente = pygame.font.SysFont(
        None,
        30
        )

    def reiniciar(self):
        self.serpiente = Serpiente()
        self.comida = Comida()
        self.puntos = 0
        self.game_over = False

    def ejecutar(self):

        while self.ejecutando:
            #mostrar menu para jugar
            if not self.iniciado:
                self.ventana.pantalla.fill(
                    NEGRO
                )
                texto = self.fuente.render(
                    "Presiona ENTER para iniciar",
                    True,
                    (255,255,255)
                )
                self.ventana.pantalla.blit(
                    texto,
                    (130,180)
                )
                pygame.display.update()

                for evento in pygame.event.get():
                    if evento.type == pygame.QUIT:
                        self.ejecutando = False
                    if evento.type == pygame.KEYDOWN:

                        if evento.key == pygame.K_RETURN:
                            self.iniciado = True
                continue

            #game over o final del juego
            if self.game_over:
                self.ventana.pantalla.fill(
                    NEGRO
                )
                texto1 = self.fuente.render(
                    "GAME OVER",
                    True,
                    (255,0,0)
                )
                texto2 = self.fuente.render(
                    "Presiona R para reiniciar",
                    True,
                    (255,255,255)
                )
                self.ventana.pantalla.blit(
                    texto1,
                    (210,150)
                )
                self.ventana.pantalla.blit(
                    texto2,
                    (140,220)
                )
                pygame.display.update()

                for evento in pygame.event.get():

                    if evento.type == pygame.QUIT:
                        self.ejecutando = False

                    if evento.type == pygame.KEYDOWN:

                        if evento.key == pygame.K_r:
                            self.reiniciar()

                continue

            #eventos por teclado e inicializacion
            for evento in pygame.event.get():
                if evento.type == pygame.QUIT:
                    self.ejecutando = False

                #avance2
                if evento.type == pygame.KEYDOWN:
                    #movimiento por teclas hacia arriba
                    if (
                        evento.key == pygame.K_UP
                        and self.serpiente.velocidad_y == 0
                    ):
                        self.serpiente.velocidad_x = 0
                        self.serpiente.velocidad_y = -20
                    #movimiento por teclas hacia abajo
                    elif (
                        evento.key == pygame.K_DOWN
                        and self.serpiente.velocidad_y == 0
                    ):
                        self.serpiente.velocidad_x = 0
                        self.serpiente.velocidad_y = 20
                    #movimiento por teclas hacia la izquierda
                    elif (
                        evento.key == pygame.K_LEFT
                        and self.serpiente.velocidad_x == 0
                    ):
                        self.serpiente.velocidad_x = -20
                        self.serpiente.velocidad_y = 0
                    #movimiento por teclas hacia la derecha
                    elif (
                        evento.key == pygame.K_RIGHT
                        and self.serpiente.velocidad_x == 0
                    ):
                        self.serpiente.velocidad_x = 20
                        self.serpiente.velocidad_y = 0

                #movimiento de la serpiente
            self.serpiente.mover()
            cabeza = self.serpiente.cuerpo[0]        #verificar si la serpiente comio

                #colisiones con paredes 
            if (
                    cabeza[0] < 0 or
                    cabeza[0] >= 600 or
                    cabeza[1] < 0 or
                    cabeza[1] >= 400
            ):
                    self.game_over = True

                #aumentar tamaño serpiente con comida
            if (
                cabeza[0] == self.comida.x and
                cabeza[1] == self.comida.y
            ):
                self.puntos += 1
                self.serpiente.crecer()
                self.comida.generar()

            self.ventana.pantalla.fill(NEGRO)

            self.serpiente.dibujar(
                self.ventana.pantalla
            )
            self.comida.dibujar(
                self.ventana.pantalla
            )

            #puntaje al comer
            texto = self.fuente.render(          #avance 2
            f"Puntos: {self.puntos}",
            True,
            (255,255,255)
            )
            self.ventana.pantalla.blit(
                texto,
                (10,10)
            )

            pygame.display.update()

            self.ventana.reloj.tick(10)

        pygame.quit()