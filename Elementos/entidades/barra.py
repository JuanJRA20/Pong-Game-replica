import turtle as tt


class Barra:
    def __init__(self, ancho, alto, color, posicion=(0, 0)):
        if ancho <= 0 or alto <= 0:
            raise ValueError("El ancho y el alto deben ser mayores que cero")
        self._turtle = tt.Turtle()
        self._ancho = ancho
        self._alto = alto
        self._turtle.shape("square")
        self._turtle.shapesize(stretch_wid=alto / 20, stretch_len=ancho / 20)
        self._turtle.color(color)
        self._turtle.speed(0)
        self._turtle.penup()
        self.Establecer_posicion(*posicion)

    ###propiedades
    @property
    def x(self):
        return self._turtle.xcor()

    @property
    def y(self):
        return self._turtle.ycor()

    @property
    def ancho(self):
        return self._ancho

    @property
    def alto(self):
        return self._alto

    ###métodos de posición
    def Establecer_posicion(self, x, y):
        self._turtle.penup()
        self._turtle.goto(x, y)

    def Establecer_x(self, x):
        self._turtle.setx(x)

    def Establecer_y(self, y):
        self._turtle.sety(y)

    def _ajustar_posicion_vertical(
        self, nueva_posicion, limite_superior, limite_inferior
    ):

        nueva_posicion = max(limite_inferior, min(nueva_posicion, limite_superior))

        self.Establecer_y(nueva_posicion)

    ###Mover verticalmente
    def Mover_vertical(
        self, direccion, velocidad, dt, limite_superior, limite_inferior
    ):
        if direccion == 0:
            return
        nueva_posicion = self.y + velocidad * direccion * dt

        self._ajustar_posicion_vertical(
            nueva_posicion, limite_superior, limite_inferior
        )

    ###limitar movimiento vertical
    def Limitar_movimiento_vertical(self, limite_superior, limite_inferior):
        self._ajustar_posicion_vertical(self.y, limite_superior, limite_inferior)
