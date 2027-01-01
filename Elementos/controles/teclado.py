import tkinter as tk


class Teclado:
    def __init__(self, Ventana, Pantalla=None):
        self._Ventana = Ventana
        self._Pantalla = Pantalla
        self._Teclas_pulsadas = set()
        self._Acciones = {}
        self._Ventana.bind_all("<KeyPress>", self.registrar_tecla)
        self._Ventana.bind_all("<KeyRelease>", self.soltar_tecla)
        self._Ventana.bind("<FocusOut>", self.perder_foco)

        if self._Pantalla is not None:
            self._Pantalla.listen()

    ###Registro de acciones
    def registrar_accion(self, tecla, accion):
        tecla = tecla.lower()
        self._Acciones[tecla] = accion

    ###Eventos internos del Teclado
    def registrar_tecla(self, event):
        tecla = event.keysym.lower()
        nueva_pulsacion = tecla not in self._Teclas_pulsadas
        self._Teclas_pulsadas.add(tecla)
        if nueva_pulsacion:
            accion = self._Acciones.get(tecla)
            if accion is not None:
                accion()

    def soltar_tecla(self, event):
        tecla = event.keysym.lower()
        if tecla in self._Teclas_pulsadas:
            self._Teclas_pulsadas.discard(tecla)

    def perder_foco(self, event=None):
        self._Teclas_pulsadas.clear()

    ###Consulta del estado del Teclado
    def tecla_pulsada(self, tecla):
        return tecla.lower() in self._Teclas_pulsadas

    def direccion(self, tecla_arriba, tecla_abajo):
        direccion = 0
        if self.tecla_pulsada(tecla_arriba):
            direccion = 1
        elif self.tecla_pulsada(tecla_abajo):
            direccion = -1
        return direccion

    def limpiar_registro(self, teclas=None):
        if teclas is None:
            self._Teclas_pulsadas.clear()
        else:
            self._Teclas_pulsadas.difference_update(tecla.lower() for tecla in teclas)
