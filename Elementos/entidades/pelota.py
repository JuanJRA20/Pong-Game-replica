import turtle as tt


class Pelota:
    def __init__(self, radio=10, color="white", posicion=(0, 0), direccion=(45)):
        if radio <= 0:
            raise ValueError("El radio de la pelota debe ser mayor que cero.")
        self._radio = radio
        self._turtle = tt.Turtle()
        self._turtle.shape("circle")
        self._turtle.shapesize(
            stretch_wid=self._radio / 10, stretch_len=self._radio / 10
        )
        self._turtle.color(color)
        self._turtle.speed(0)
        self._turtle.penup()
        self.Establecer_posicion(*posicion)
        self.Establecer_direccion(direccion)

    ###Propiedades

    @property
    def x(self):
        return self._turtle.xcor()

    @property
    def y(self):
        return self._turtle.ycor()

    @property
    def direccion(self):
        return self._turtle.heading()

    @property
    def radio(self):
        return self._radio

    ###movimiento
    def mover(self, velocidad, dt):
        distancia = velocidad * dt
        self._turtle.forward(distancia)

    ###modificar posiciones
    def Establecer_posicion(self, x, y):
        self._turtle.goto(x, y)

    def Establecer_x(self, x):
        self._turtle.setx(x)

    def Establecer_y(self, y):
        self._turtle.sety(y)

    ###Modificar direccion

    def Establecer_direccion(self, angulo):
        self._turtle.setheading(angulo)

    ###Reinicio de pelota

    def Reiniciar(self, x=0, y=0, direccion=(45)):
        self.Establecer_posicion(x, y)
        self.Establecer_direccion(direccion)
