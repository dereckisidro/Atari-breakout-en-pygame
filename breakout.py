import pygame
import math

pygame.init()

# VENTANA DEL JUEGO
pantalla = pygame.display.set_mode((800, 600))
pygame.display.set_caption("Atari Breakout")

# VARIABLES DE LA PLATAFORMA
plataforma_x = 350
plataforma_y = 550
plataforma_ancho = 100
plataforma_alto = 15
plataforma_x_cambio = 0

# VARIABLES DE LA PELOTA (dependiendo los valores del 4,-4 se puede mover horizontal y verticamente)
pelota_radio = 8
pelota_x = plataforma_x + plataforma_ancho // 2
pelota_y = plataforma_y - pelota_radio
pelota_x_cambio = 4
pelota_y_cambio = -4

# CONFIGURACION DE DIFICULTAD
velocidad_maxima = 10
factor_aumento = 1.1
rebotes_para_aumentar = 3

# SISTEMA DE PUNTUACION
puntos = 0
valores_bloques = [60, 50, 40, 30, 20, 10]

# SISTEMA DE VIDAS
vidas_maximas = 3
vidas = vidas_maximas

# CONFIGURACION DE LOS BLOQUES
filas = 6
columnas = 8

total_bloques = filas * columnas

bloque_ancho = 70
bloque_alto = 25

separacion = 5

# CALCULAR ANCHO TOTAL
ancho_total = (
    columnas * bloque_ancho
    + (columnas - 1) * separacion
)

# CENTRAR BLOQUES AUTOMATICAMENTE
margen_x = (pantalla.get_width() - ancho_total) // 2
margen_y = 80

# LISTA DE BLOQUES
bloques = []

# COLORES DE LOS BLOQUES
colores = [
    (255, 0, 0),      # Rojo
    (255, 128, 0),    # Naranja
    (255, 255, 0),    # Amarillo
    (0, 200, 0),      # Verde
    (0, 100, 255),     # Azul
    (160, 32, 240)    # Morado
]

# ESTADO DE LA PELOTA
pelota_activa = False

# MODO DEPURACION
mostrar_hitbox = False

# CONTADOR DE REBOTES
rebotes = 0

# CONTROL DE FPS
reloj = pygame.time.Clock()

# FUENTE DE TEXTO
fuente = pygame.font.Font(None, 30)

fuente_victoria = pygame.font.Font(None, 64)

# FUNCION DIBUJAR PLATAFORMA
def plataforma(x, y):
    pygame.draw.rect(
        pantalla,
        (255, 255, 255),
        (x, y, plataforma_ancho, plataforma_alto)
    )

# FUNCION DIBUJAR PELOTA
def pelota(x, y):
    pygame.draw.circle(
        pantalla,
        (255, 255, 0),
        (int(x), int(y)),
        pelota_radio
    )

# FUNCION CREAR RECTANGULO DE LA PELOTA
def obtener_rectangulo_pelota(x, y):

    rectangulo = pygame.Rect(
        int(x) - pelota_radio,
        int(y) - pelota_radio,
        pelota_radio * 2,
        pelota_radio * 2
    )

    return rectangulo

# FUNCION MOSTRAR REBOTES
def mostrar_rebotes():

    texto = fuente.render(
        f"Rebotes: {rebotes}",
        True,
        (255, 255, 255)
    )

    pantalla.blit(texto, (10, 10))

# FUNCION DETECTAR COLISION
def hay_colision(x, y, y_anterior):

    if (
        pelota_y_cambio > 0
        and y_anterior + pelota_radio <= plataforma_y
        and y + pelota_radio >= plataforma_y
        and x + pelota_radio >= plataforma_x
        and x - pelota_radio <= plataforma_x + plataforma_ancho
    ):
        return True

    else:
        return False

# FUNCION CALCULAR RAPIDEZ
def calcular_velocidad():

    if pelota_activa == False:
        return 0

    velocidad = math.sqrt(
        pelota_x_cambio ** 2 +
        pelota_y_cambio ** 2
    )

    return velocidad

# FUNCION MOSTRAR VELOCIDAD
def mostrar_velocidad():

    velocidad = calcular_velocidad()

    texto = fuente.render(
        f"Velocidad: {velocidad:.2f}",
        True,
        (255, 255, 0)
    )

    pantalla.blit(
        texto,
        (800 - texto.get_width() - 10, 10)
    )

# FUNCION CREAR BLOQUES
def crear_bloques():

    bloques.clear()

    for fila in range(filas):

        for columna in range(columnas):

            # Calcular posicion horizontal
            x = margen_x + columna * (bloque_ancho + separacion)

            # Calcular posicion vertical
            y = margen_y + fila * (bloque_alto + separacion)

            # Crear rectangulo
            bloque = pygame.Rect(
                x,
                y,
                bloque_ancho,
                bloque_alto
            )

            # Seleccionar color
            color = colores[fila % len(colores)]
            
            #Seleccionar puntuacion
            valor = valores_bloques[
                fila % len(valores_bloques)
            ]

            # Guardar bloque, color y valor 
            bloques.append([bloque, color, valor])

# CREAR BLOQUES INICIALES
crear_bloques()

print(f"Cantidad de bloques: {len(bloques)}")

# FUNCION DIBUJAR BLOQUES
def dibujar_bloques():

    for rectangulo, color, valor in bloques:

        # Relleno del bloque
        pygame.draw.rect(pantalla, color, rectangulo)

        # Borde del bloque
        pygame.draw.rect(
            pantalla,
            (200, 200, 200),
            rectangulo,
            1
        )

# FUNCION MOSTRAR BLOQUES RESTANTES
def mostrar_bloques():

    cantidad = len(bloques)

    texto = fuente.render(
        f"Bloques restantes: {cantidad}",
        True,
        (255, 255, 255)
    )

    x = (pantalla.get_width() - texto.get_width()) // 2

    pantalla.blit(texto, (x, 40))

# FUNCION MOSTRAR PUNTOS
def mostrar_puntos():

    texto = fuente.render(
        f"Puntos: {puntos}",
        True,
        (255, 255, 255)
    )

    pantalla.blit(texto, (10, 40))

# FUNCION MOSTRAR BLOQUES DESTRUIDOS
def mostrar_destruidos():

    destruidos = total_bloques - len(bloques)

    texto = fuente.render(
        f"Destruidos: {destruidos}/{total_bloques}",
        True,
        (255, 255, 255)
    )

    x = (pantalla.get_width() - texto.get_width()) // 2

    pantalla.blit(texto, (x, 10))

# FUNCION MOSTRAR PORCENTAJE DE PROGRESO
def mostrar_progreso():

    destruidos = total_bloques - len(bloques)

    porcentaje = destruidos / total_bloques * 100

    texto = fuente.render(
        f"Progreso: {porcentaje:.1f}%",
        True,
        (0, 255, 0)
    )

    x = pantalla.get_width() - texto.get_width() - 10

    pantalla.blit(texto, (x, 40))

    # FUNCION MOSTRAR VICTORIA
def mostrar_victoria():

    titulo = fuente_victoria.render(
        "¡VICTORIA!",
        True,
        (0, 255, 0)
    )

    mensaje = fuente.render(
        "Destruiste todos los bloques",
        True,
        (255, 255, 255)
    )

    reinicio = fuente.render(
        "Presiona R para reiniciar",
        True,
        (255, 255, 255)
    )

    centro_x = pantalla.get_width() // 2
    centro_y = pantalla.get_height() // 2

    pantalla.blit(
        titulo,
        titulo.get_rect(
            center=(centro_x, centro_y - 45)
        )
    )

    pantalla.blit(
        mensaje,
        mensaje.get_rect(
            center=(centro_x, centro_y + 10)
        )
    )

    pantalla.blit(
        reinicio,
        reinicio.get_rect(
            center=(centro_x, centro_y + 45)
        )
    )

# FUNCION DETERMINAR ESTADO DEL JUEGO
def estado_juego():

    if vidas == 0:
        return "game_over"

    elif len(bloques) == 0:
        return "victoria"

    elif pelota_activa == False:
        return "esperando"

    else:
        return "jugando"

# FUNCION DIBUJAR CORAZON
def dibujar_corazon(x, y, color):

    # Circulo izquierdo
    pygame.draw.circle(
        pantalla, color, (x + 6, y + 6), 6
    )

    # Circulo derecho
    pygame.draw.circle(
        pantalla, color, (x + 14, y + 6), 6
    )

    # Triangulo inferior
    pygame.draw.polygon(
        pantalla,
        color,
        [
            (x, y + 7),
            (x + 20, y + 7),
            (x + 10, y + 20)
        ]
    )

# FUNCION MOSTRAR VIDAS
def mostrar_vidas():

    texto = fuente.render(
        f"Vidas: {vidas}",
        True,
        (255, 255, 255)
    )

    pantalla.blit(texto, (10, 573))

    inicio_x = 20 + texto.get_width()

    for i in range(vidas_maximas):

        if i < vidas:
            color = (255, 50, 50)

        else:
            color = (70, 70, 70)

        dibujar_corazon(
            inicio_x + i * 28,
            575,
            color
        )

# FUNCION MOSTRAR TEXTO CENTRADO
def texto_centrado(mensaje, color, y, tipo_fuente):

    texto = tipo_fuente.render(
        mensaje,
        True,
        color
    )

    rect = texto.get_rect(
        center=(pantalla.get_width() // 2, y)
    )

    pantalla.blit(texto, rect)

def mostrar_espera():

    if vidas == vidas_maximas:

        texto_centrado(
            "Presiona ESPACIO para jugar",
            (255, 255, 255),
            340,
            fuente
        )

    else:

        texto_centrado(
            "¡VIDA PERDIDA!",
            (255, 50, 50),
            320,
            fuente_victoria
        )

        texto_centrado(
            f"Te quedan {vidas} vidas",
            (255, 255, 0),
            370,
            fuente
        )

        texto_centrado(
            "Presiona ESPACIO para continuar",
            (255, 255, 255),
            405,
            fuente
        )

# FUNCION MOSTRAR GAME OVER
def mostrar_game_over():

    texto_centrado(
        "GAME OVER",
        (255, 50, 50),
        320,
        fuente_victoria
    )

    texto_centrado(
        f"Puntuacion final: {puntos}",
        (255, 255, 255),
        370,
        fuente
    )

    texto_centrado(
        "Presiona R para reiniciar",
        (255, 255, 255),
        405,
        fuente
    )

# FUNCION REINICIAR JUEGO
def reiniciar_juego():

    global vidas, puntos, rebotes, pelota_activa
    global pelota_x, pelota_y
    global pelota_x_cambio, pelota_y_cambio
    global plataforma_x, plataforma_x_cambio

    # REINICIAR CONTADORES
    vidas = vidas_maximas
    puntos = 0
    rebotes = 0

    # REINICIAR ESTADO
    pelota_activa = False

    # CENTRAR PLATAFORMA
    plataforma_x = (
        pantalla.get_width() - plataforma_ancho
    ) // 2

    plataforma_x_cambio = 0

    # REINICIAR POSICION DE LA PELOTA
    pelota_x = plataforma_x + plataforma_ancho // 2
    pelota_y = plataforma_y - pelota_radio

    # REINICIAR VELOCIDAD
    pelota_x_cambio = 4
    pelota_y_cambio = -4

    # REGENERAR BLOQUES
    crear_bloques()

    # INFORMACION EN TERMINAL
    print("Juego reiniciado")
    print(f"Vidas: {vidas}")
    print(f"Puntos: {puntos}")
    print(f"Bloques: {len(bloques)}")


# BUCLE PRINCIPAL
se_ejecuta = True

while se_ejecuta:

    # Fondo negro (por que si)
    pantalla.fill((0, 0, 0))

    # EVENTOS (movimiento de plataforma)
    for evento in pygame.event.get():

        if evento.type == pygame.QUIT:
            se_ejecuta = False

        # Presionar una tecla
        if evento.type == pygame.KEYDOWN:

            if evento.key == pygame.K_LEFT:
                if estado_juego() in ("esperando", "jugando"):
                    plataforma_x_cambio = -6

            
            if evento.key == pygame.K_RIGHT:
                if estado_juego() in ("esperando", "jugando"):
                    plataforma_x_cambio = 6

             #LANZAR PELOTA
            if evento.key == pygame.K_SPACE:

                if estado_juego() == "esperando":
                    pelota_activa = True
                    pelota_x_cambio = 4
                    pelota_y_cambio = -4

            if evento.key == pygame.K_r:
                reiniciar_juego()
            
            # ACTIVAR O DESACTIVAR HITBOX
            if evento.key == pygame.K_h:

                mostrar_hitbox = not mostrar_hitbox

        # Soltar una tecla
        if evento.type == pygame.KEYUP:

            if evento.key == pygame.K_LEFT or evento.key == pygame.K_RIGHT:
                plataforma_x_cambio = 0

    # ACTUALIZAR POSICION DE LA PLATAFORMA
    if estado_juego() in ("esperando", "jugando"):

        plataforma_x += plataforma_x_cambio

    # LIMITES DE LA PLATAFORMA
    if plataforma_x <= 0:
        plataforma_x = 0

    elif plataforma_x >= 800 - plataforma_ancho:
        plataforma_x = 800 - plataforma_ancho

    # PELOTA EN ESPERA
    if estado_juego() == "esperando":

        pelota_x = plataforma_x + plataforma_ancho // 2
        pelota_y = plataforma_y - pelota_radio

    elif estado_juego() == "jugando":

        # GUARDAR POSICIONES ANTERIORES
        pelota_x_anterior = pelota_x
        pelota_y_anterior = pelota_y

        # MOVIMIENTO DE LA PELOTA
        pelota_x += pelota_x_cambio
        pelota_y += pelota_y_cambio

        # REBOTE EN PAREDES LATERALES
        if pelota_x <= pelota_radio:
            pelota_x = pelota_radio
            pelota_x_cambio *= -1

        elif pelota_x >= 800 - pelota_radio:
            pelota_x = 800 - pelota_radio
            pelota_x_cambio *= -1

        # REBOTE EN PARED SUPERIOR
        if pelota_y <= pelota_radio:
            pelota_y = pelota_radio
            pelota_y_cambio *= -1

        # COLISION ENTRE PELOTA Y PLATAFORMA
        colision = hay_colision(
            pelota_x,
            pelota_y,
            pelota_y_anterior
        )

        if colision:

            # CORREGIR POSICION
            pelota_y = plataforma_y - pelota_radio

            # INVERTIR DIRECCION
            pelota_y_cambio *= -1

            # CONTADOR DE REBOTES
            rebotes += 1

            # AUMENTAR VELOCIDAD CADA 3 REBOTES
            if rebotes % rebotes_para_aumentar == 0:

                pelota_x_cambio *= factor_aumento
                pelota_y_cambio *= factor_aumento

                # LIMITAR VELOCIDAD HORIZONTAL
                if pelota_x_cambio > velocidad_maxima:
                    pelota_x_cambio = velocidad_maxima

                elif pelota_x_cambio < -velocidad_maxima:
                    pelota_x_cambio = -velocidad_maxima

                # LIMITAR VELOCIDAD VERTICAL
                if pelota_y_cambio > velocidad_maxima:
                    pelota_y_cambio = velocidad_maxima

                elif pelota_y_cambio < -velocidad_maxima:
                    pelota_y_cambio = -velocidad_maxima

                print("¡Aumento de velocidad!")

            print(f"Rebotes: {rebotes}")
            print(f"Velocidad: {calcular_velocidad():.2f}")
            print("-" * 30)

        # COLISION ENTRE PELOTA Y BLOQUES

        # Rectangulo actual
        pelota_rect = obtener_rectangulo_pelota(
            pelota_x,
            pelota_y
        )

        # Rectangulo anterior
        pelota_rect_anterior = obtener_rectangulo_pelota(
            pelota_x_anterior,
            pelota_y_anterior
        )

        # RECORRER COPIA DE LA LISTA
        for bloque in bloques[:]:

            rectangulo = bloque[0]

            if pelota_rect.colliderect(rectangulo):

                # IMPACTO DESDE ABAJO
                if pelota_rect_anterior.top >= rectangulo.bottom:

                    pelota_y = rectangulo.bottom + pelota_radio
                    pelota_y_cambio *= -1

                # IMPACTO DESDE ARRIBA
                elif pelota_rect_anterior.bottom <= rectangulo.top:

                    pelota_y = rectangulo.top - pelota_radio
                    pelota_y_cambio *= -1

                # IMPACTO DESDE LA IZQUIERDA
                elif pelota_rect_anterior.right <= rectangulo.left:

                    pelota_x = rectangulo.left - pelota_radio
                    pelota_x_cambio *= -1

                # IMPACTO DESDE LA DERECHA
                elif pelota_rect_anterior.left >= rectangulo.right:

                    pelota_x = rectangulo.right + pelota_radio
                    pelota_x_cambio *= -1

                # CASO ESPECIAL DE SUPERPOSICION
                else:

                    if pelota_y_cambio < 0:
                        pelota_y = rectangulo.bottom + pelota_radio
                    else:
                        pelota_y = rectangulo.top - pelota_radio

                    pelota_y_cambio *= -1

                # ELIMINAR BLOQUE
                bloques.remove(bloque)

                # AUMENTAR PUNTUACION
                puntos += bloque[2]

                print(f"Bloque destruido: +{bloque[2]} puntos")
                print(f"Puntos totales: {puntos}")
                print(f"Bloques restantes: {len(bloques)}")
                print("-" * 30)


                break

        # COMPROBAR VICTORIA
        if len(bloques) == 0:
            pelota_activa = False

        # PERDER VIDA SI CAE LA PELOTA
        elif pelota_y - pelota_radio >= pantalla.get_height():

            vidas -= 1

            pelota_activa = False

            pelota_x = plataforma_x + plataforma_ancho // 2
            pelota_y = plataforma_y - pelota_radio

            print(f"Vidas restantes: {vidas}")

    # DIBUJAR BLOQUES
    dibujar_bloques()

    # DIBUJAR PLATAFORMA
    plataforma(plataforma_x, plataforma_y)

    # DIBUJAR PELOTA
    pelota(pelota_x, pelota_y)
    
    # MOSTRAR HITBOX
    if mostrar_hitbox:

        rect_hitbox = obtener_rectangulo_pelota(
            pelota_x,
            pelota_y
        )

        pygame.draw.rect(
            pantalla,
            (0, 150, 255),
            rect_hitbox,
            1
        )

    # MOSTRAR CONTADOR DE REBOTES
    mostrar_rebotes()

    # MOSTRAR VELOCIDAD
    mostrar_velocidad()

    # MOSTRAR BLOQUES RESTANTES
    mostrar_bloques()

    # MOSTRAR PUNTUACION
    mostrar_puntos()

    # MOSTRAR NUMERO DE BLOQUES DESTRUIDOS
    mostrar_destruidos()

    # MOSTRAR PROGRESO
    mostrar_progreso()

    # MOSTRAR VIDAS
    mostrar_vidas()

    # NUEVO: MOSTRAR ESTADO DEL JUEGO
    if estado_juego() == "game_over":

        mostrar_game_over()

    elif estado_juego() == "victoria":

        mostrar_victoria()

    elif estado_juego() == "esperando":

        mostrar_espera()


    # ACTUALIZAR PANTALLA
    pygame.display.update()

    # LIMITAR FPS
    reloj.tick(60)

pygame.quit()
