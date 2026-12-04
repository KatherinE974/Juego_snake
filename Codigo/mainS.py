#EJECUCION DEL PROGRAMA

from ventana import Ventana
from juego import Juego

ventana = Ventana()

juego = Juego(ventana)

juego.ejecutar()