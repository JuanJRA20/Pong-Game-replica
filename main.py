### Importaciones

import turtle as tt
import time as t
from Elementos.entidades.pelota import Pelota
from Elementos.entidades.barra import Barra
from Elementos.controles.teclado import Teclado
from Elementos.controles.mouse import Mouse
from Elementos.interfaz.HUD import HUD
from Logica_juego.estado_juego import EstadoJuego

###Variables de la pantalla
Ancho_pantalla = 800
Altura_pantalla = 600
Ancho_minimo_ventana = 400
Altura_minima_ventana = 300

###Variables del HUB
Altura_HUD = 90
Radio_boton_pausa = 18

###variables de la bola
Radio_bola = 10
Margen_bola = 50
variacion_velocidad = 20


###variables de las barras
Altura_barras = 100
Ancho_barras = 20
Margen_lateral = 50

P_Tecla_pulsada = False
Velocidad_barras = 300

### variables de velocidad
Velocidad_min = 180
Velocidad_max = 1000
velocidad_bola = 200

Estado = EstadoJuego(velocidad_bola_inicial=velocidad_bola)

###Pantalla
Screen = tt.Screen()
Screen.title("Pong Game")
Screen.bgcolor("black")
Screen.setup(width=Ancho_pantalla, height=Altura_pantalla)

Screen.tracer(0)

# obtener lienzo
Canvas = Screen.getcanvas()

# obtener pantalla principal
Ventana = Canvas.winfo_toplevel()

# establecer tamaño minimo de ventana
Ventana.minsize(Ancho_minimo_ventana, Altura_minima_ventana)

### Objetos del juego
pelota = Pelota(radio=Radio_bola, color="white", posicion=(0, 0), direccion=45)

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

### objeto HUD
hud = HUD(
    pantalla=Screen,
    altura=Altura_HUD,
    radio_boton_pausa=Radio_boton_pausa,
    color_fondo="#202B3A",
    color_texto="white",
)

###Timer
Timer = tt.Turtle()
Timer.color("white")
Timer.hideturtle()
Timer.penup()

### variables de geometría de la pantalla

# Mitad de la pantalla
Mitad_ancho_pantalla = Ancho_pantalla / 2
Mitad_altura_pantalla = Altura_pantalla / 2

# Límites verticales de las barras
limite_barra_superior = Mitad_altura_pantalla - Altura_barras / 2 - Altura_HUD
limite_barra_inferior = -Mitad_altura_pantalla + Altura_barras / 2

# Límites verticales de la pelota
limite_pelota_superior = Mitad_altura_pantalla - Radio_bola - Altura_HUD
limite_pelota_inferior = -Mitad_altura_pantalla + Radio_bola

# Límites horizontales para detectar cuándo sale la pelota
limite_salida_derecho = Mitad_ancho_pantalla + Radio_bola
limite_salida_izquierdo = -Mitad_ancho_pantalla - Radio_bola

###Funciones del HUD


def actualizar_hud():
    hud.dibujar_HUD(
        puntos_izquierda=Estado.puntos_izquierda,
        puntos_derecha=Estado.puntos_derecha,
        tiempo_partida=Estado.tiempo_partida,
        pausado=Estado.pausado,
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
    limite_barra_superior = Mitad_altura_pantalla - Altura_barras / 2 - Altura_HUD
    limite_barra_inferior = -Mitad_altura_pantalla + Altura_barras / 2

    # nuevos límites de la pelota
    limite_pelota_superior = Mitad_altura_pantalla - Radio_bola - Altura_HUD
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
    actualizar_hud()


Canvas.bind("<Configure>", actualizar_pantalla, add="+")

###funciones de movimiento

teclado = None
raton = None


def movimiento_barras(paddle, tecla_arriba, tecla_abajo, dt):

    direccion = Teclado_control.direccion(tecla_arriba, tecla_abajo)
    paddle.Mover_vertical(
        direccion, Velocidad_barras, dt, limite_barra_superior, limite_barra_inferior
    )


###Funciones de velocidad
def cambiar_velocidad(velocidad_nueva):
    Estado.velocidad_bola = max(Velocidad_min, min(velocidad_nueva, Velocidad_max))


def aumentar_velocidad():
    cambiar_velocidad(Estado.velocidad_bola + variacion_velocidad)


def disminuir_velocidad():
    cambiar_velocidad(Estado.velocidad_bola - variacion_velocidad / 2)


###Funciones de colision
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


###Funciones de pausa
def alternar_pausa():
    Estado.pausado = not Estado.pausado
    # Evitar que las barras sigan moviéndose al reanudar
    Teclado_control.limpiar_registro({"w", "s", "up", "down"})
    Timer.clear()
    if Estado.pausado:
        Timer.setposition(0, 0)
        Timer.write(
            "PAUSA\nPulsa P para continuar", align="center", font=("Arial", 24, "bold")
        )
        print("Juego pausado")
    else:
        Timer.clear()
        print("Juego reanudado")

    actualizar_hud()


###Funcion de cierre
def cerrar_juego():
    Estado.jugando = False
    Teclado_control.limpiar_registro()
    Ventana.destroy()


Ventana.protocol("WM_DELETE_WINDOW", cerrar_juego)

###Inicializar controladores

# Teclado
Teclado_control = Teclado(Ventana, Screen)

# Acciones especiales del teclado
Teclado_control.registrar_accion("p", alternar_pausa)
Teclado_control.registrar_accion("e", aumentar_velocidad)
Teclado_control.registrar_accion("q", disminuir_velocidad)

# Raton
Mouse_control = Mouse(Screen)

Mouse_control.registar_zona_circular(
    nombre="boton_pausa",
    obtener_centro=hud.obtener_centro_boton_pausa,
    radio=hud.radio_boton_pausa,
    accion=alternar_pausa,
)

###Inicializar la pantalla y el HUD

actualizar_pantalla()
actualizar_hud()
Screen.update()

###Cuenta atras inicial
for i in range(3, 0, -1):

    if not Estado.jugando:
        break
    Timer.clear()
    Timer.setpos(0, 0)
    Timer.write(
        str("starting in" + str(i)), align="center", font=("Arial", 30, "normal")
    )
    print("starting in " + str(i))
    inicio = t.perf_counter()

    while Estado.jugando and t.perf_counter() - inicio < 1:

        Screen.update()
        t.sleep(0.01)

# Comprobar si se cerró durante la cuenta atrás
if not Estado.jugando:
    Screen.bye()
    raise SystemExit

Timer.clear()
Screen.update()

# Reiniciar referencia temporal después de la cuenta atrás
Estado.tiempo_anterior = t.perf_counter()


###Bucle del juego
def juego(Estado):

    tiempo_actual = t.perf_counter()
    dt = min(tiempo_actual - Estado.tiempo_anterior, 0.05)

    Estado.tiempo_anterior = tiempo_actual

    if not Estado.pausado:
        Estado.tiempo_partida += dt
        Segundo_actual = int(Estado.tiempo_partida)
        if Segundo_actual != Estado.ultimo_segundo_mostrado:
            Estado.ultimo_segundo_mostrado = Segundo_actual
            actualizar_hud()

        movimiento_barras(Barra_izquierda, "w", "s", dt)
        movimiento_barras(Barra_derecha, "Up", "Down", dt)

        if tiempo_actual >= Estado.reinicio:

            pelota.mover(Estado.velocidad_bola, dt)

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
                Estado.puntos_izquierda += 1
                punto_marcado = True
            elif pelota.x <= limite_salida_izquierdo:
                Estado.puntos_derecha += 1
                punto_marcado = True

            if punto_marcado:
                pelota.Reiniciar(direccion=45)

                Estado.velocidad_bola = Estado.velocidad_bola_inicial
                # Esperar un segundo sin bloquear la ventana
                Estado.reinicio = tiempo_actual + 1
                actualizar_hud()

    ###Actualizar pantalla
    Screen.update()
    if Estado.jugando:
        Ventana.after(16, juego, Estado)


Ventana.after(0, juego, Estado)
Ventana.mainloop()
