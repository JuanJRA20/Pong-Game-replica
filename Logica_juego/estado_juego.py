import time as t


class EstadoJuego:

    def __init__(self, velocidad_bola_inicial=200):

        # ------------------------------------------
        # ESTADO GENERAL
        # ------------------------------------------

        self.jugando = True
        self.pausado = False

        # ------------------------------------------
        # TIEMPO
        # ------------------------------------------

        self.tiempo_anterior = t.perf_counter()

        self.tiempo_partida = 0.0

        self.ultimo_segundo_mostrado = -1

        self.reinicio = 0.0

        # ------------------------------------------
        # PUNTUACIÓN
        # ------------------------------------------

        self.puntos_izquierda = 0
        self.puntos_derecha = 0

        # ------------------------------------------
        # VELOCIDAD
        # ------------------------------------------

        self.velocidad_bola_inicial = velocidad_bola_inicial
        self.velocidad_bola = self.velocidad_bola_inicial
