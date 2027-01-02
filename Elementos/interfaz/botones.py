import turtle as tt


class Boton:
    def __init__(
        self,
        centro,
        tipo="circular",
        radio=18,
        ancho=120,
        alto=40,
        color_fondo="#202B3A",
        color_contenido="#FFFFFF",
        fuente=("Arial", 12, "bold"),
    ):

        if tipo not in ("circular", "rectangular"):
            raise ValueError("El tipo debe ser 'circular' o 'rectangular'.")

        if tipo == "circular" and radio <= 0:
            raise ValueError("El radio debe ser positivo.")

        if tipo == "rectangular" and (ancho <= 0 or alto <= 0):
            raise ValueError("El ancho y el alto deben ser positivos.")

        if not callable(centro):
            if not isinstance(centro, (tuple, list)) or len(centro) != 2:
                raise ValueError(
                    "El centro debe ser una función o unas coordenadas (x, y)."
                )

        ### Inicializar atributos del botón
        self._centro = centro
        self._tipo = tipo
        self._radio = radio
        self._ancho = ancho
        self._alto = alto
        self._color_fondo = color_fondo
        self._color_contenido = color_contenido
        self._fuente = fuente

        ###inicializar el turtle del botón
        self._turtle = tt.Turtle()
        self._turtle.hideturtle()
        self._turtle.penup()

    ###propiedades
    @property
    def radio(self):
        return self._radio

    @property
    def ancho(self):
        return self._ancho

    @property
    def alto(self):
        return self._alto

    ###coordenada del boton
    def obtener_centro(self):
        if callable(self._centro):
            return self._centro()
        return self._centro

    def obtener_limites(self):
        x, y = self.obtener_centro()
        if self._tipo == "circular":

            return (x - self._radio, y - self._radio, x + self._radio, y + self._radio)

        if self._tipo == "rectangular":
            return (
                x - self._ancho / 2,
                y - self._alto / 2,
                x + self._ancho / 2,
                y + self._alto / 2,
            )
        raise ValueError("Tipo de botón desconocido.")

    ###Dibujar rectangulos
    def _dibujar_rectangulo(self, X, Y, Ancho, Altura, color=None):

        turtle = self._turtle
        color = color if color is not None else self._color_fondo
        turtle.penup()
        turtle.goto(X, Y)
        turtle.setheading(0)
        turtle.color(color)
        turtle.fillcolor(color)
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
    def _dibujar_circulo(self, X, Y, Radio, color=None):
        turtle = self._turtle
        color = color if color is not None else self._color_fondo
        turtle.penup()
        turtle.goto(X, Y - Radio)
        turtle.setheading(0)
        turtle.pencolor(color)
        turtle.fillcolor(color)
        turtle.pensize(1)
        turtle.begin_fill()
        turtle.pendown()
        turtle.circle(Radio)
        turtle.end_fill()
        turtle.penup()

    ###Dibujar simbolo de pausa
    def _dibujar_simbolo_pausa(self, X, Y):
        self._dibujar_rectangulo(X - 7, Y + 7, 4, 14, color=self._color_fondo)
        self._dibujar_rectangulo(X + 3, Y + 7, 4, 14, color=self._color_fondo)

    ###Dibujar simbolo de reproduccion
    def _dibujar_simbolo_reproduccion(self, x, y):
        turtle = self._turtle
        turtle.penup()
        turtle.goto(x - 5, y - 8)
        turtle.setheading(0)
        turtle.color(self._color_fondo)
        turtle.fillcolor(self._color_fondo)
        turtle.begin_fill()
        turtle.pendown()
        turtle.goto(x + 8, y)
        turtle.goto(x - 5, y + 8)
        turtle.goto(x - 5, y - 8)
        turtle.end_fill()
        turtle.penup()

    ###Dibujar texto
    def _dibujar_texto(self, x, y, texto):
        turtle = self._turtle
        turtle.penup()
        turtle.goto(x, y - self._fuente[1] / 2)
        turtle.color(self._color_contenido)
        turtle.write(texto, align="center", font=self._fuente)

    ###Dibujar contenido
    def _dibujar_contenido(self, x, y, contenido):
        if contenido is None:
            return

        if contenido == "pause":

            if self._tipo != "circular":
                raise ValueError("El símbolo de pausa requiere un botón circular.")

            self._dibujar_simbolo_pausa(x, y)

        elif contenido == "play":

            if self._tipo != "circular":
                raise ValueError(
                    "El símbolo de reproducción requiere un botón circular."
                )

            self._dibujar_simbolo_reproduccion(x, y)

        elif isinstance(contenido, str):

            self._dibujar_texto(x, y, contenido)

        else:

            raise TypeError("El contenido debe ser texto, 'pause', 'play' o None.")

    ###Dibujar boton completo
    def dibujar(self, contenido=None):
        self.limpiar()

        x, y = self.obtener_centro()

        # Dibujar la forma exterior
        if self._tipo == "circular":
            self._dibujar_circulo(x, y, self._radio, color=self._color_contenido)

        elif self._tipo == "rectangular":
            self._dibujar_rectangulo(
                x - self._ancho / 2, y + self._alto / 2, self._ancho, self._alto
            )
        else:
            raise ValueError("Tipo de botón desconocido.")

        # Dibujar su contenido
        self._dibujar_contenido(x, y, contenido)

        self._turtle.hideturtle()

    ###Limpiar representacion
    def limpiar(self):
        self._turtle.clear()
