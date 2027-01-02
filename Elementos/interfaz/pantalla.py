import turtle as tt


class Pantalla:
    def __init__(
        self,
        ancho=800,
        alto=600,
        ancho_minimo=400,
        alto_minimo=300,
        titulo="Juego Pong",
        color_fondo="black",
    ):

        ###Configuracion de turtle
        self._screen = tt.Screen()
        self._screen.title(titulo)
        self._screen.bgcolor(color_fondo)
        self._screen.setup(width=ancho, height=alto)
        self._screen.tracer(0)

        ### Configuracion de tkinter
        self._canvas = self._screen.getcanvas()
        self._ventana = self._canvas.winfo_toplevel()
        self._ventana.minsize(width=ancho_minimo, height=alto_minimo)

        ###Control de eventos
        self._callback_redimensionamiento = None
        self._ultimas_dimensiones = None
        self._cerrada = False

    ###propiedades
    @property
    def screen(self):
        return self._screen

    @property
    def canvas(self):
        return self._canvas

    @property
    def ventana(self):
        return self._ventana

    @property
    def cerrada(self):
        return self._cerrada

    ###Dimensiones de la ventana
    def dimensiones(self):
        ancho = self._screen.window_width()
        alto = self._screen.window_height()
        return ancho, alto

    ###Redimensionamiento de la ventana
    def registrar_redimensionamiento(self, callback):
        self._callback_redimensionamiento = callback
        self._canvas.bind("<Configure>", self._al_redimensionar)

    def _al_redimensionar(self, event):
        # ignorar eventos que no provienen del canvas
        if event.widget != self._canvas:
            return

        ancho = event.width
        alto = event.height

        if ancho <= 1 or alto <= 1:
            return

        nuevas_dimensiones = (ancho, alto)

        # evitar procesar el mismo tamaño varias veces
        if nuevas_dimensiones == self._ultimas_dimensiones:
            return
        self._ultimas_dimensiones = nuevas_dimensiones

        # notificar al programa del evento

        if self._callback_redimensionamiento is not None:
            self._callback_redimensionamiento(ancho, alto)

    ###Cierre de la ventana
    def registrar_cierre(self, callback):
        self._ventana.protocol("WM_DELETE_WINDOW", callback)

    ###actualizacion grafica
    def actualizar(self):
        if not self._cerrada:
            self._screen.update()

    ###recepcion de eventos
    def escuchar(self):
        if not self._cerrada:
            self._screen.listen()

    ###programacion de eventos
    def programar(self, milisegundos, evento, *argumentos):
        if self._cerrada:
            return None

        return self._ventana.after(milisegundos, evento, *argumentos)

    ###Iniciar ciclo de eventos
    def inicio(self):
        if not self._cerrada:
            self._ventana.mainloop()

    ###Cerrar ventana
    def cerrar(self):
        if not self._cerrada:
            self._cerrada = True
            self._screen.bye()
