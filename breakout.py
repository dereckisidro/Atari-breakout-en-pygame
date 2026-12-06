
import pygame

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

# NUEVO: ESTADO DE LA PELOTA
pelota_activa = False

# CONTROL DE FPS
reloj = pygame.time.Clock()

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
        (x, y),
        pelota_radio
    )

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
                plataforma_x_cambio = -6
            
            if evento.key == pygame.K_RIGHT:
                plataforma_x_cambio = 6

             #LANZAR PELOTA
            if evento.key == pygame.K_SPACE:
                if pelota_activa == False:
                    pelota_activa = True
                    pelota_x_cambio = 4
                    pelota_y_cambio = -4

            

        # Soltar una tecla
        if evento.type == pygame.KEYUP:

            if evento.key == pygame.K_LEFT or evento.key == pygame.K_RIGHT:
                plataforma_x_cambio = 0

    # ACTUALIZAR POSICION
    plataforma_x += plataforma_x_cambio

    # GUARDAR POSICION ANTERIOR
    pelota_y_anterior = pelota_y

    # MOVIMIENTO DE LA PELOTA
    pelota_x += pelota_x_cambio
    pelota_y += pelota_y_cambio

    # REBOTE EN PAREDES LATERALES
    if pelota_x <= pelota_radio:
        pelota_x = pelota_radio
        pelota_x_cambio *= -1

    # REBOTE EN PARED SUPERIOR
    if pelota_y <= pelota_radio:
        pelota_y = pelota_radio
        pelota_y_cambio *= -1

    elif pelota_x >= 800 - pelota_radio:
        pelota_x = 800 - pelota_radio
        pelota_x_cambio *= -1
    
    # PELOTA FUERA DE LA PANTALLA
    if pelota_y - pelota_radio >= 600:

        pelota_activa = False

        pelota_x = plataforma_x + plataforma_ancho // 2
        pelota_y = plataforma_y - pelota_radio

    # COLISION ENTRE PELOTA Y PLATAFORMA
    colision = hay_colision(
        pelota_x,
        pelota_y,
        pelota_y_anterior
     )

    if colision:
        pelota_y = plataforma_y - pelota_radio
        pelota_y_cambio *= -1

    # LIMITES DE LA PANTALLA
    if plataforma_x <= 0:
        plataforma_x = 0

    elif plataforma_x >= 800 - plataforma_ancho:
        plataforma_x = 800 - plataforma_ancho
    
    # PELOTA EN ESPERA
    if pelota_activa == False:

        pelota_x = plataforma_x + plataforma_ancho // 2
        pelota_y = plataforma_y - pelota_radio

    else:

        # GUARDAR POSICION ANTERIOR
        pelota_y_anterior = pelota_y
    
    # REINICIAR PELOTA SI CAE
        if pelota_y - pelota_radio >= 600:

            pelota_activa = False

            pelota_x = plataforma_x + plataforma_ancho // 2
            pelota_y = plataforma_y - pelota_radio



    # DIBUJAR PLATAFORMA
    plataforma(plataforma_x, plataforma_y)

    # DIBUJAR PELOTA
    pelota(pelota_x, pelota_y)

    # ACTUALIZAR PANTALLA
    pygame.display.update()

    # LIMITAR FPS
    reloj.tick(60)

pygame.quit()
