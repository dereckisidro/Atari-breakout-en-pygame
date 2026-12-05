
import pygame

pygame.init()

# VENTANA DEL VIDEOJUEGO
pantalla = pygame.display.set_mode((800, 600))
pygame.display.set_caption("Atari Breakout")

# VARIABLES DE LA PLATAFORMA
plataforma_x = 350
plataforma_y = 550
plataforma_ancho = 100
plataforma_alto = 15
plataforma_x_cambio = 0

# CONTROL DE FPS
reloj = pygame.time.Clock()

# FUNCION DIBUJAR PLATAFORMA
def plataforma(x, y):
    pygame.draw.rect(
        pantalla,
        (255, 255, 255),
        (x, y, plataforma_ancho, plataforma_alto)
    )


# BUCLE PRINCIPAL
se_ejecuta = True

while se_ejecuta:

    # Fondo negro
    pantalla.fill((0, 0, 0))

    # EVENTOS
    for evento in pygame.event.get():

        if evento.type == pygame.QUIT:
            se_ejecuta = False

        # Presionar una tecla
        if evento.type == pygame.KEYDOWN:

            if evento.key == pygame.K_LEFT:
                plataforma_x_cambio = -6

            if evento.key == pygame.K_RIGHT:
                plataforma_x_cambio = 6

        # Soltar una tecla
        if evento.type == pygame.KEYUP:

            if evento.key == pygame.K_LEFT or evento.key == pygame.K_RIGHT:
                plataforma_x_cambio = 0

    # ACTUALIZAR POSICION
    plataforma_x += plataforma_x_cambio

    # LIMITES DE LA PANTALLA
    if plataforma_x <= 0:
        plataforma_x = 0

    elif plataforma_x >= 800 - plataforma_ancho:
        plataforma_x = 800 - plataforma_ancho

    # DIBUJAR PLATAFORMA
    plataforma(plataforma_x, plataforma_y)

    # ACTUALIZAR PANTALLA
    pygame.display.update()

    # LIMITAR FPS
    reloj.tick(60)

pygame.quit()
