### Importaciones

import turtle as tt
import time as t
from Elementos.entidades.pelota import Pelota
from Elementos.entidades.barra import Barra

###Variables de la pantalla
Ancho_pantalla = 800
Altura_pantalla = 600
Ancho_minimo_ventana = 400
Altura_minima_ventana = 300

###Variables del HUB
Puntos_jugador_izquierda = 0
Puntos_jugador_derecha = 0
Altura_hub = 50
Tiempo_partida = 0
Ultimo_segundo_mostrado = -1
Radio_boton_pausa = 15

###Pantalla
Screen = tt.Screen()
Screen.title("Pong Game")
Screen.bgcolor("black")
Screen.setup(width=Ancho_pantalla, height=Altura_pantalla)

###variables de la bola
Radio_bola = 10
Margen_bola = 50
variacion_velocidad = 20

### Objetos del juego
pelota = Pelota(radio=Radio_bola, color="white", posicion=(0, 0), direccion=45)

###configuracion inicial del juego
jugando = True
Pausado = False
Tiempo_anterior = t.perf_counter()
Reinicio = 0

###variables de las barras
Altura_barras = 100
Ancho_barras = 20
Margen_lateral = 50
limite_barra_superior = Screen.window_height() / 2 - Altura_barras / 2
limite_barra_inferior = -Screen.window_height() / 2 + Altura_barras / 2

### Barras del juego
Barra_izquierda = Barra(
    ancho=Ancho_barras,
    alto=Altura_barras,
    color="white",
    posicion=(-Ancho_pantalla / 2 + Ancho_barras, 0),
)
Barra_derecha = Barra(
    ancho=Ancho_barras,
    alto=Altura_barras,
    color="white",
    posicion=(Ancho_pantalla / 2 - Ancho_barras, 0),
)
Distancia_barras = 10
Teclas_pulsadas = set()
P_Tecla_pulsada = False
Velocidad_barras = 300

###Timer
Timer = tt.Turtle()
Timer.color("white")
Timer.hideturtle()
Timer.penup()

# panel del HUB
Panel = tt.Turtle()
Panel.hideturtle()
Panel.penup()
Panel.speed(0)

### variables de velocidad
Velocidad_min = 180
Velocidad_max = 1000
velocidad_bola = 200
velocidad_bola_inicial = velocidad_bola
### variables de geometría de la pantalla

# Mitad de la pantalla
Mitad_ancho_pantalla = Ancho_pantalla / 2
Mitad_altura_pantalla = Altura_pantalla / 2

# Límites verticales de las barras
limite_barra_superior = Mitad_altura_pantalla - Altura_barras / 2
limite_barra_inferior = -Mitad_altura_pantalla + Altura_barras / 2

# Límites verticales de la pelota
limite_pelota_superior = Mitad_altura_pantalla - Radio_bola
limite_pelota_inferior = -Mitad_altura_pantalla + Radio_bola

# Límites horizontales para detectar cuándo sale la pelota
limite_salida_derecho = Mitad_ancho_pantalla + Radio_bola
limite_salida_izquierdo = -Mitad_ancho_pantalla - Radio_bola


###Funcion para dibujar el rectangulo espacio donde estara el HUB
def Dibujar_Rectangulo_HUB(X, Y, Ancho, Altura, Color):
    Panel.penup()
    Panel.goto(X, Y)
    Panel.setheading(0)
    Panel.color(Color)
    Panel.fillcolor(Color)
    Panel.begin_fill()
    Panel.pendown()
    for i in range(2):
        Panel.forward(Ancho)
        Panel.right(90)
        Panel.forward(Altura)
        Panel.right(90)
    Panel.end_fill()
    Panel.penup()


###Funcion para dibujar el HUB
def Dibujar_HUB():
    Panel.clear()

    Dibujar_Rectangulo_HUB(
        -Mitad_ancho_pantalla,
        Mitad_altura_pantalla,
        Ancho_pantalla,
        Altura_hub,
        "#202B3A",
    )

    ###Marcador izquierdo
    Panel.color("white")
    Panel.goto(-Mitad_ancho_pantalla + 90, Mitad_altura_pantalla - 45)
    Panel.write(
        f"Jugador 1   {Puntos_jugador_izquierda}",
        align="center",
        font=("Arial", 13, "bold"),
    )

    ###Marcador derecho
    Panel.color("white")
    Panel.goto(Mitad_ancho_pantalla - 90, Mitad_altura_pantalla - 45)
    Panel.write(
        f"Jugador 2   {Puntos_jugador_derecha}",
        align="center",
        font=("Arial", 13, "bold"),
    )

    ###Boton circular de pausa
    boton_x = 0
    boton_y = Mitad_altura_pantalla - 25
    Panel.penup()
    Panel.goto(boton_x, boton_y - Radio_boton_pausa)
    Panel.setheading(0)
    Panel.color("#FFFFFF")
    Panel.fillcolor("#FFFFFF")
    Panel.begin_fill()
    Panel.pendown()
    Panel.circle(Radio_boton_pausa)
    Panel.end_fill()
    Panel.penup()

    ###Dibujar el simbolo correspondiente al estado de pausa
    if not Pausado:

        ###Dibujar simbolo de "pausa" dos rectangulos
        Dibujar_Rectangulo_HUB(boton_x - 5, boton_y + 7, 4, 14, "#202B3A")
        Dibujar_Rectangulo_HUB(boton_x + 3, boton_y + 7, 4, 14, "#202B3A")
    else:
        ###Dibujar simbolo de "play" un triangulo
        Panel.color("#202B3A")
        Panel.fillcolor("#202B3A")

        Panel.penup()
        Panel.goto(boton_x - 5, boton_y - 8)
        Panel.begin_fill()
        Panel.pendown()
        Panel.goto(boton_x + 8, boton_y)
        Panel.goto(boton_x - 5, boton_y + 8)
        Panel.goto(boton_x - 5, boton_y - 8)
        Panel.end_fill()
        Panel.penup()

    ###Temporizador
    minutos = int(Tiempo_partida // 60)
    segundos = int(Tiempo_partida % 60)
    Tiempo_formateado = f"{minutos:02d}:{segundos:02d}"
    Panel.color("white")
    Panel.goto(0, Mitad_altura_pantalla - 82)
    Panel.write(
        Tiempo_formateado,
        align="center",
        font=("Arial", 13, "bold"),
    )


### Funcion para volver la pantalla responsive
def actualizar_pantalla(event=None):
    global Mitad_ancho_pantalla, Mitad_altura_pantalla
    global limite_barra_superior, limite_barra_inferior
    global limite_pelota_superior, limite_pelota_inferior
    global limite_salida_derecho, limite_salida_izquierdo

    # obtener dimensiones actuales de la pantalla
    if event is not None:
        Ancho_pantalla = event.width
        Altura_pantalla = event.height
    else:
        Ancho_pantalla = Screen.window_width()
        Altura_pantalla = Screen.window_height()

    # Evitar malas redimensiones
    if Ancho_pantalla <= 1 or Altura_pantalla <= 1:
        return

    # nuevas mitades de la pantalla
    Mitad_ancho_pantalla = Ancho_pantalla / 2
    Mitad_altura_pantalla = Altura_pantalla / 2

    # nuevos límites de las barras
    limite_barra_superior = Mitad_altura_pantalla - Altura_barras / 2 - Altura_hub
    limite_barra_inferior = -Mitad_altura_pantalla + Altura_barras / 2

    # nuevos límites de la pelota
    limite_pelota_superior = Mitad_altura_pantalla - Radio_bola - Altura_hub
    limite_pelota_inferior = -Mitad_altura_pantalla + Radio_bola

    # nuevos límites de salida
    limite_salida_derecho = Mitad_ancho_pantalla + Radio_bola
    limite_salida_izquierdo = -Mitad_ancho_pantalla - Radio_bola

    # Reposicionar las barrar laterales
    posicion_x = max(Ancho_barras / 2, Mitad_ancho_pantalla - Margen_lateral)

    Barra_izquierda.Establecer_x(-posicion_x)
    Barra_derecha.Establecer_x(posicion_x)

    # Comprobar que las barras siguen dentro de la pantalla
    Barra_izquierda.Limitar_movimiento_vertical(
        limite_barra_superior, limite_barra_inferior
    )

    Barra_derecha.Limitar_movimiento_vertical(
        limite_barra_superior, limite_barra_inferior
    )

    # Comprobar que la pelota sigue dentro del área visible
    pelota.Establecer_y(
        max(limite_pelota_inferior, min(pelota.y, limite_pelota_superior))
    )

    pelota.Establecer_x(
        max(
            -Mitad_ancho_pantalla + Radio_bola,
            min(pelota.x, Mitad_ancho_pantalla - Radio_bola),
        )
    )
    Dibujar_HUB()


###Configurar el redimensionamiento de la pantalla

# obtener lienzo
Canvas = Screen.getcanvas()

# obtener pantalla principal
Ventana = Canvas.winfo_toplevel()

# establecer tamaño minimo de ventana
Ventana.minsize(Ancho_minimo_ventana, Altura_minima_ventana)

# Configurar evento de redimensionamiento
Ventana.bind("<Configure>", actualizar_pantalla, add="+")

# llamamos la funcion para actualizar la pantalla inicialmente
actualizar_pantalla()


###cuenta atras para empezar el juego

for i in range(3, 0, -1):

    if not jugando:
        break
    Timer.clear()
    Timer.setpos(0, 0)
    Timer.write(
        str("starting in" + str(i)), align="center", font=("Arial", 30, "normal")
    )
    print("starting in " + str(i))
    t.sleep(1)

if not jugando:
    Screen.bye()
    raise SystemExit

Timer.clear()


###Funcion de alternar pausa
def alternar_pausa():
    global Pausado
    Pausado = not Pausado
    # Evitar que las barras sigan moviéndose al reanudar
    Teclas_pulsadas.difference_update({"w", "s", "up", "down"})
    Timer.clear()
    if Pausado:
        Timer.setposition(0, 0)
        Timer.write(
            "PAUSA\nPulsa P para continuar", align="center", font=("Arial", 24, "bold")
        )
        print("Juego pausado")
    else:
        Timer.clear()
        print("Juego reanudado")

    Dibujar_HUB()


def pulsar_boton_pausa(x, y):
    boton_x = 0
    boton_y = Mitad_altura_pantalla - 25
    distancia_x = abs(x - boton_x)
    distancia_y = abs(y - boton_y)
    margen = Radio_boton_pausa + 5
    if distancia_x <= margen and distancia_y <= margen:
        alternar_pausa()


###Funciones de movimiento de las barras
def registrar_tecla(event):
    global P_Tecla_pulsada
    Tecla_pulsada = event.keysym.lower()
    if Tecla_pulsada == "p":
        if not P_Tecla_pulsada:
            P_Tecla_pulsada = True
            alternar_pausa()
        return
    Teclas_pulsadas.add(Tecla_pulsada)


def soltar_tecla(event):
    global P_Tecla_pulsada
    Tecla_pulsada = event.keysym.lower()
    if Tecla_pulsada == "p":
        P_Tecla_pulsada = False
    Teclas_pulsadas.discard(Tecla_pulsada)


def movimiento_barras(paddle, tecla_arriba, tecla_abajo, dt):

    direccion = 0
    if tecla_arriba.lower() in Teclas_pulsadas:
        direccion += 1
    if tecla_abajo.lower() in Teclas_pulsadas:
        direccion -= 1
    paddle.Mover_vertical(
        direccion, Velocidad_barras, dt, limite_barra_superior, limite_barra_inferior
    )


###Cerrar juego
def cerrar_juego():
    global jugando
    jugando = False
    Teclas_pulsadas.clear()
    Ventana.destroy()


Canvas.bind("<KeyPress>", registrar_tecla, add="+")
Canvas.bind("<KeyRelease>", soltar_tecla, add="+")
Ventana.protocol("WM_DELETE_WINDOW", cerrar_juego)
Screen.onclick(pulsar_boton_pausa)

Screen.listen()


### funcion de velocidad de la bola
def cambiar_velocidad(velocidad_nueva):
    global velocidad_bola
    velocidad_bola = max(Velocidad_min, min(velocidad_nueva, Velocidad_max))


def aumentar_velocidad():
    cambiar_velocidad(velocidad_bola + variacion_velocidad)


def disminuir_velocidad():
    cambiar_velocidad(velocidad_bola - variacion_velocidad / 2)


###Funciones de colisión de la pelota con las barras


def comprobar_colision(pelota, paddle, direccion):

    Distancia_contacto = paddle.ancho / 2 + pelota.radio

    Distancia_limite = paddle.x - direccion * Distancia_contacto

    Pelota_toca_barra = ((pelota.x - Distancia_limite) * direccion) >= 0

    Pelota_alineada = abs(pelota.y - paddle.y) <= (paddle.alto / 2 + pelota.radio)

    if Pelota_toca_barra and Pelota_alineada:
        pelota.Establecer_x(Distancia_limite)
        pelota.Establecer_direccion((180 - pelota.direccion) % 360)
        print("ball hit the paddle")
        aumentar_velocidad()
        return True
    return False


###Bucle del juego

Screen.tracer(0)


def juego():
    global Tiempo_anterior, jugando, velocidad_bola, Reinicio, Tiempo_partida, Ultimo_segundo_mostrado

    if not jugando:
        return

    tiempo_actual = t.perf_counter()
    dt = min(tiempo_actual - Tiempo_anterior, 0.05)

    Tiempo_anterior = tiempo_actual
    Tiempo_partida += dt
    Segundo_actual = int(Tiempo_partida)
    if Segundo_actual != Ultimo_segundo_mostrado:
        Ultimo_segundo_mostrado = Segundo_actual
        Dibujar_HUB()

    if not Pausado:
        movimiento_barras(Barra_izquierda, "w", "s", dt)
        movimiento_barras(Barra_derecha, "Up", "Down", dt)

        if tiempo_actual >= Reinicio:

            pelota.mover(velocidad_bola, dt)

            if pelota.y >= limite_pelota_superior:
                pelota.Establecer_y(limite_pelota_superior)
                angulo = pelota.direccion
                pelota.Establecer_direccion((360 - angulo) % 360)
            elif pelota.y <= limite_pelota_inferior:
                pelota.Establecer_y(limite_pelota_inferior)
                angulo = pelota.direccion
                pelota.Establecer_direccion((360 - angulo) % 360)

            Angulo = pelota.direccion

            # Comprobar hacia qué dirección se desplaza la pelota
            if Angulo < 90 or Angulo > 270:
                comprobar_colision(pelota, Barra_derecha, 1)
            elif 90 < Angulo < 270:
                comprobar_colision(pelota, Barra_izquierda, -1)

            ###Comprobar que la pelota no sale de la pantalla lateralmente
            punto_marcado = False
            if pelota.x >= limite_salida_derecho:
                Puntos_jugador_izquierda += 1
                punto_marcado = True
            elif pelota.x <= limite_salida_izquierdo:
                Puntos_jugador_derecha += 1
                punto_marcado = True
            else:
                pass

            if punto_marcado:
                pelota.reiniciar(direccion=45)
                # Esperar un segundo sin bloquear la ventana
                Reinicio = tiempo_actual + 1
                Dibujar_HUB()

    ###Actualizar pantalla
    Screen.update()
    if jugando:
        Ventana.after(16, juego)


Ventana.after(0, juego)
Ventana.mainloop()
