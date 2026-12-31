### Importaciones

import turtle as tt
import time as t


###Variables de la pantalla
Ancho_pantalla = 800
Altura_pantalla = 600
Ancho_minimo_ventana = 400
Altura_minima_ventana = 300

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
Ball = tt.Turtle()
Ball.shape("circle")
Ball.shapesize(stretch_wid=1, stretch_len=1)
Ball.color("white")
Ball.penup()
Ball.setposition(0, 0)

###configuracion inicial del juego
Ball.setheading(45)
jugando = True
Pausado = False
Tiempo_anterior = t.perf_counter()
Reinicio = 0

###variables de las barras 
Altura_barras = 100
Ancho_barras = 20
Margen_lateral = 50
limite_barra_superior = Screen.window_height()/2 - Altura_barras/2
limite_barra_inferior = -Screen.window_height()/2 + Altura_barras/2

### Barras del juego
Barra_izquierda = tt.Turtle()
Barra_izquierda.shape("square")
Barra_izquierda.color("white")
Barra_izquierda.shapesize(stretch_wid=Altura_barras/20, stretch_len=Ancho_barras/20)
Barra_izquierda.penup()
Barra_izquierda.speed(0)
Barra_izquierda.setposition(-Ancho_pantalla/2 + Ancho_barras, 0)
Barra_derecha = tt.Turtle()
Barra_derecha.shape("square")
Barra_derecha.color("white")
Barra_derecha.shapesize(stretch_wid=Altura_barras/20, stretch_len=Ancho_barras/20)
Barra_derecha.penup()
Barra_derecha.speed(0)
Barra_derecha.setposition(Ancho_pantalla/2 - Ancho_barras, 0)
Distancia_barras = 10
Teclas_pulsadas = set()
Velocidad_barras = 300

###Timer 
Timer = tt.Turtle()
Timer.color("white")
Timer.hideturtle()
Timer.penup()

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

### Funcion para volver la pantalla responsive

def actualizar_pantalla(event=None):
    global Mitad_ancho_pantalla, Mitad_altura_pantalla
    global limite_barra_superior, limite_barra_inferior
    global limite_pelota_superior, limite_pelota_inferior
    global limite_salida_derecho, limite_salida_izquierdo

    #obtener dimensiones actuales de la pantalla
    if event is not None:
        Ancho_pantalla = event.width
        Altura_pantalla = event.height
    else:
        Ancho_pantalla = Screen.window_width()
        Altura_pantalla = Screen.window_height()

    #Evitar malas redimensiones
    if Ancho_pantalla <= 1 or Altura_pantalla <= 1:
        return

    #nuevas mitades de la pantalla
    Mitad_ancho_pantalla = Ancho_pantalla / 2
    Mitad_altura_pantalla = Altura_pantalla / 2

    #nuevos límites de las barras
    limite_barra_superior = Mitad_altura_pantalla - Altura_barras / 2
    limite_barra_inferior = -Mitad_altura_pantalla + Altura_barras / 2

    #nuevos límites de la pelota
    limite_pelota_superior = Mitad_altura_pantalla - Radio_bola
    limite_pelota_inferior = -Mitad_altura_pantalla + Radio_bola

    #nuevos límites de salida
    limite_salida_derecho = Mitad_ancho_pantalla + Radio_bola
    limite_salida_izquierdo = -Mitad_ancho_pantalla - Radio_bola

    #Reposicionar las barrar laterales
    posicion_x = max(Ancho_barras / 2, Mitad_ancho_pantalla - Margen_lateral)

    Barra_izquierda.setx(-posicion_x)
    Barra_derecha.setx(posicion_x)

    # Comprobar que las barras siguen dentro de la pantalla
    Barra_izquierda.sety(max(limite_barra_inferior, min(Barra_izquierda.ycor(), limite_barra_superior)))

    Barra_derecha.sety(max(limite_barra_inferior, min(Barra_derecha.ycor(), limite_barra_superior)))

    # Comprobar que la pelota sigue dentro del área visible
    Ball.sety(max(limite_pelota_inferior, min(Ball.ycor(), limite_pelota_superior)))

    Ball.setx(max(-Mitad_ancho_pantalla + Radio_bola, min(Ball.xcor(), Mitad_ancho_pantalla - Radio_bola)))

###Configurar el redimensionamiento de la pantalla

#obtener lienzo
Canvas = Screen.getcanvas()

#obtener pantalla principal
Ventana = Canvas.winfo_toplevel()

#establecer tamaño minimo de ventana
Ventana.minsize(Ancho_minimo_ventana, Altura_minima_ventana)

#Configurar evento de redimensionamiento
Ventana.bind("<Configure>", actualizar_pantalla, add="+")

#llamamos la funcion para actualizar la pantalla inicialmente
actualizar_pantalla()

###cuenta atras para empezar el juego

for i in range(3, 0, -1):

    if not jugando:
        break
    Timer.clear()
    Timer.setpos(0, Altura_pantalla /2 - 50)
    Timer.write(str("starting in" + str(i)), align="center", font=("Arial", 30, "normal"))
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
        Timer.write("PAUSA\nPulsa P para continuar", align="center", font=("Arial", 24, "bold"))
        print("Juego pausado")
    else:
        Timer.clear()
        print("Juego reanudado")

###Funciones de movimiento de las barras
def registrar_tecla(event):
    Tecla_pulsada = event.keysym.lower()
    if Tecla_pulsada == "p":
        if Tecla_pulsada not in Teclas_pulsadas:
            Teclas_pulsadas.add(Tecla_pulsada)
            alternar_pausa()
        else:
            Teclas_pulsadas.discard(Tecla_pulsada)
        return
    Teclas_pulsadas.add(Tecla_pulsada)
    
def soltar_tecla(event):
    Teclas_pulsadas.discard(event.keysym.lower())

def movimiento_barras(paddle, tecla_arriba, tecla_abajo, dt):

    direccion = 0
    if tecla_arriba.lower() in Teclas_pulsadas:
        direccion += 1
    if tecla_abajo.lower() in Teclas_pulsadas:
        direccion -= 1
    if direccion == 0:
        return
    nueva_posicion = paddle.ycor() + Velocidad_barras * direccion * dt

    nueva_posicion = max(
        limite_barra_inferior,
        min(nueva_posicion, limite_barra_superior)
    )

    paddle.sety(nueva_posicion)

###Cerrar juego
def cerrar_juego():
    global jugando
    jugando = False
    Teclas_pulsadas.clear()

Ventana.bind_all("<KeyPress>", registrar_tecla, add="+")
Ventana.bind_all("<KeyRelease>", soltar_tecla, add="+")
Ventana.protocol("WM_DELETE_WINDOW", cerrar_juego)

Screen.listen()

### funcion de velocidad de la bola
def cambiar_velocidad(velocidad_nueva):
    global velocidad_bola
    velocidad_bola = max(Velocidad_min, min(velocidad_nueva, Velocidad_max))

def aumentar_velocidad():
    cambiar_velocidad(velocidad_bola + variacion_velocidad)

def disminuir_velocidad():
    cambiar_velocidad(velocidad_bola - variacion_velocidad/2)

###Funciones de colisión de la pelota con las barras

def comprobar_colision(paddle, direccion):

    Distancia_contacto = Ancho_barras / 2 + Radio_bola

    Distancia_limite = paddle.xcor() - direccion * Distancia_contacto

    Pelota_toca_barra = ((Ball.xcor() - Distancia_limite) * direccion) >= 0

    Pelota_alineada = abs(Ball.ycor() - paddle.ycor()) <= (Altura_barras / 2 + Radio_bola)

    if Pelota_toca_barra and Pelota_alineada:
        Ball.setx(Distancia_limite)
        Ball.setheading((180 - Ball.heading()) % 360)
        print("ball hit the paddle")
        aumentar_velocidad()
        return True
    return False

###Bucle del juego 

Screen.tracer(0)


while jugando:
    tiempo_actual = t.perf_counter()
    dt = min(tiempo_actual - Tiempo_anterior, 0.05)

    Tiempo_anterior = tiempo_actual
    if not Pausado:
        movimiento_barras(Barra_izquierda, "w", "s", dt)
        movimiento_barras(Barra_derecha, "Up", "Down", dt)

        if tiempo_actual < Reinicio:
            Screen.update()
            t.sleep(1/60)
            continue

        Ball.forward(velocidad_bola * dt)

        if Ball.ycor() >= limite_pelota_superior:
            Ball.sety(limite_pelota_superior)
            angulo = Ball.heading()
            Ball.setheading((360 - angulo) % 360)
        elif Ball.ycor() <= limite_pelota_inferior:
            Ball.sety(limite_pelota_inferior)
            angulo = Ball.heading()
            Ball.setheading((360 - angulo) % 360)

        Angulo = Ball.heading()

        # Comprobar hacia qué dirección se desplaza la pelota
        if Angulo < 90 or Angulo > 270:
            comprobar_colision(Barra_derecha, 1)
        elif 90 < Angulo < 270:
            comprobar_colision(Barra_izquierda, -1)


        ###Comprobar que la pelota no sale de la pantalla lateralmente
        if (Ball.xcor() >= limite_salida_derecho or Ball.xcor() <= limite_salida_izquierdo):
            Ball.setposition(0, 0)
            Ball.setheading(45)
            velocidad_bola = velocidad_bola_inicial
            # Esperar un segundo sin bloquear la ventana
            Reinicio = tiempo_actual + 1

        if not jugando:
            break

        ###Actualizar pantalla
        Screen.update()
        t.sleep(1/60)

Screen.bye()
    