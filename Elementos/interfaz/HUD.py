import turtle as tt


class HUD:
    def __init__(
        self,
        pantalla,
        altura=90,
        radio_boton_pausa=18,
        color_fondo="#202B3A",
        color_texto="white",
    ):
        if altura <= 0:
            raise ValueError("La altura debe ser mayor que 0")
        if radio_boton_pausa <= 0:
            raise ValueError("El radio del botón de pausa debe ser mayor que 0")
        self._pantalla = pantalla
        self._altura = altura
        self._radio_boton_pausa = radio_boton_pausa
        self._color_fondo = color_fondo
        self._color_texto = color_texto
        self._turtle = tt.Turtle()
        self._turtle.hideturtle()
        self._turtle.speed(0)
        self._turtle.penup()

    ###propiedades

    @property
    def altura(self):
        return self._altura

    @property
    def radio_boton_pausa(self):
        return self._radio_boton_pausa

    ###Coordenadas del boton de pausa

    def obtener_centro_boton_pausa(self):
        superior = self._pantalla.window_height() / 2
        return (0, superior - 25)

    ###Dibujar rectangulos

    def _dibujar_rectangulo(self, X, Y, Ancho, Altura, Color):
        turtle = self._turtle
        turtle.penup()
        turtle.goto(X, Y)
        turtle.setheading(0)
        turtle.color(Color)
        turtle.fillcolor(Color)
        turtle.begin_fill()
        turtle.pendown()
        for i in range(2):
            turtle.forward(Ancho)
            turtle.right(90)
            turtle.forward(Altura)
            turtle.right(90)
        turtle.end_fill()
        turtle.penup()

    ###Dibujar circulo
    def _dibujar_circulo(self, X, Y, Radio, Color):
        turtle = self._turtle
        turtle.penup()
        turtle.goto(X, Y - Radio)
        turtle.setheading(0)
        turtle.color(Color)
        turtle.fillcolor(Color)
        turtle.begin_fill()
        turtle.pendown()
        turtle.circle(Radio)
        turtle.end_fill()
        turtle.penup()

    ###Dibujar simbolo de pausa
    def _dibujar_simbolo_pausa(self, X, Y):
        color = self._color_fondo
        self._dibujar_rectangulo(X - 7, Y + 7, 4, 13, color)
        self._dibujar_rectangulo(X + 3, Y + 7, 4, 13, color)

    ###Dibujar simbolo de reproduccion
    def _dibujar_simbolo_reproduccion(self, x, y):
        turtle = self._turtle
        color = self._color_fondo
        turtle.penup()
        turtle.goto(x - 5, y - 8)
        turtle.setheading(0)
        turtle.color(color)
        turtle.fillcolor(color)
        turtle.begin_fill()
        turtle.pendown()
        turtle.goto(x + 8, y)
        turtle.goto(x - 5, y + 8)
        turtle.goto(x - 5, y - 8)
        turtle.end_fill()
        turtle.penup()

    ###Dibujar boton de pausa
    def _dibujar_boton_pausa(self, pausado):
        X, Y = self.obtener_centro_boton_pausa()
        self._dibujar_circulo(X, Y, self._radio_boton_pausa, "white")
        if pausado:
            self._dibujar_simbolo_reproduccion(X, Y)
        else:
            self._dibujar_simbolo_pausa(X, Y)

    ###Dibujar marcador
    def _dibujar_marcador(
        self, puntos_izquierda, puntos_derecha, superior, mitad_ancho
    ):
        turtle = self._turtle
        turtle.penup()
        turtle.color(self._color_texto)
        ###Marcador izquierdo
        turtle.goto(-mitad_ancho + 90, superior - 53)
        turtle.write(
            f"Jugador 1   {puntos_izquierda}",
            align="center",
            font=("Arial", 13, "bold"),
        )

        ###Marcador derecho
        turtle.goto(mitad_ancho - 90, superior - 53)
        turtle.write(
            f"Jugador 2   {puntos_derecha}",
            align="center",
            font=("Arial", 13, "bold"),
        )
        turtle.penup()

    ###Dibujar temporizador
    def _dibujar_temporizador(self, tiempo_partida, superior):

        minutos = int(tiempo_partida // 60)
        segundos = int(tiempo_partida % 60)
        Tiempo_formateado = f"{minutos:02d}:{segundos:02d}"
        turtle = self._turtle
        turtle.color(self._color_texto)
        turtle.goto(0, superior - 82)
        turtle.write(
            Tiempo_formateado,
            align="center",
            font=("Arial", 13, "bold"),
        )

    ###Dibujar HUD completo
    def dibujar_HUD(self, puntos_izquierda, puntos_derecha, tiempo_partida, pausado):
        self._turtle.clear()
        ancho = self._pantalla.window_width()
        alto = self._pantalla.window_height()
        superior = alto / 2
        mitad_ancho = ancho / 2

        # dibujar fondo
        self._dibujar_rectangulo(
            -mitad_ancho, superior, ancho, self._altura, self._color_fondo
        )
        self._dibujar_marcador(puntos_izquierda, puntos_derecha, superior, mitad_ancho)
        self._dibujar_temporizador(tiempo_partida, superior)
        self._dibujar_boton_pausa(pausado)
