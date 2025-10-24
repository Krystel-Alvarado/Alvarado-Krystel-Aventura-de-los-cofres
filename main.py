# Proyecto Final - Juego en Python 
# Nombre: Krystel Dayana Alvarado Pérez
# Aventura de los cofres
# Fecha: 25/10/2025 
# Carrera: Ingeniería en Sistemas

import pygame
import sys
from logica import iniciar_juego, obtener_pregunta, verificar_respuesta

pygame.init()

# --- Configuración de ventana ---
ANCHO, ALTO = 800, 600
ventana = pygame.display.set_mode((ANCHO, ALTO))
pygame.display.set_caption("⚔️ Aventura de los Cofres ⚔️")

# --- Colores ---
BLANCO = (255, 255, 255)
AZUL_OSCURO = (40, 10, 60)

# --- Fuentes ---
fuente_titulo = pygame.font.SysFont("Trebuchet MS", 48, bold=True)
fuente_texto = pygame.font.SysFont("Trebuchet MS", 28)
fuente_pequena = pygame.font.SysFont("Trebuchet MS", 22)

# --- Imágenes ---
fondo = pygame.image.load("imagenes/fondo.gif")
fondo = pygame.transform.scale(fondo, (ANCHO, ALTO))
cofre_cerrado = pygame.image.load("imagenes/cofre1.png")
cofre_abierto = pygame.image.load("imagenes/cofre2.png")
vida_icono = pygame.image.load("imagenes/corazon.png")
vida_icono = pygame.transform.scale(vida_icono, (30, 30))

# --- Estado del juego ---
estado = "menu"
nombre_jugador = ""
texto_usuario = ""
pregunta_actual = None
vidas = 3
mensaje = ""
mostrar_respuesta = False

# --- Función auxiliar para texto centrado ---
def dibujar_texto(texto, fuente, color, y):
    render = fuente.render(texto, True, color)
    rect = render.get_rect(center=(ANCHO // 2, y))
    ventana.blit(render, rect)

# --- Dibujar vidas ---
def dibujar_vidas(cantidad):
    for i in range(cantidad):
        x = 20 + i * 40
        ventana.blit(vida_icono, (x, 20))

# --- Función principal ---
def juego():
    global estado, nombre_jugador, texto_usuario, pregunta_actual, vidas, mensaje, mostrar_respuesta

    reloj = pygame.time.Clock()
    iniciar_juego()
    pregunta_actual = obtener_pregunta()

    while True:
        for evento in pygame.event.get():
            if evento.type == pygame.QUIT:
                pygame.quit()
                sys.exit()

            # --- Eventos teclado ---
            if evento.type == pygame.KEYDOWN:
                if evento.key == pygame.K_ESCAPE:
                    estado = "menu"
                    return

                # --- Menú principal ---
                if estado == "menu":
                    if evento.key == pygame.K_RETURN:  # ENTER -> Iniciar
                        estado = "nombre"
                        texto_usuario = ""
                    elif evento.key == pygame.K_r:  # R -> Reglas
                        estado = "reglas"

                # --- Pantalla de reglas ---
                elif estado == "reglas":
                    if evento.key == pygame.K_RETURN:
                        estado = "menu"

                # --- Ingreso de nombre ---
                elif estado == "nombre":
                    if evento.key == pygame.K_RETURN and texto_usuario.strip() != "":
                        nombre_jugador = texto_usuario
                        estado = "jugando"
                        iniciar_juego()
                        vidas = 3
                        pregunta_actual = obtener_pregunta()
                    elif evento.key == pygame.K_BACKSPACE:
                        texto_usuario = texto_usuario[:-1]
                    else:
                        texto_usuario += evento.unicode

                # --- Juego en progreso ---
                elif estado == "jugando":
                    if evento.key == pygame.K_RETURN:
                        if mostrar_respuesta:
                            mostrar_respuesta = False
                            mensaje = ""
                            pregunta_actual = obtener_pregunta()
                        else:
                            resultado, correcto, respuesta_correcta = verificar_respuesta(texto_usuario)

                            if resultado == "correcto":
                                mensaje = "✅ ¡Correcto!"
                            elif resultado == "incorrecto":
                                mensaje = f"❌ Incorrecto. Era: {respuesta_correcta.capitalize()}."
                                vidas -= 1
                            elif resultado == "sin_vidas":
                                vidas = 0
                                estado = "perdedor"
                            elif resultado == "fin":
                                if vidas > 0:
                                    estado = "ganador"
                                else:
                                    estado = "perdedor"

                            mostrar_respuesta = True
                            texto_usuario = ""
                    elif evento.key == pygame.K_BACKSPACE:
                        texto_usuario = texto_usuario[:-1]
                    else:
                        texto_usuario += evento.unicode

                # --- Estados finales ---
                elif estado in ["fin", "ganador", "perdedor"]:
                    if evento.key == pygame.K_RETURN:
                        estado = "menu"

        # --- Dibujar pantalla según estado ---
        ventana.blit(fondo, (0, 0))

        if estado == "menu":
            dibujar_texto("⚔️ Aventura de los Cofres ⚔️", fuente_titulo, BLANCO, 160)
            dibujar_texto("[ENTER] Iniciar Aventura", fuente_texto, BLANCO, 280)
            dibujar_texto("[R] Ver reglas", fuente_texto, BLANCO, 330)
            dibujar_texto("[ESC] Salir", fuente_pequena, BLANCO, 380)

        elif estado == "reglas":
            panel = pygame.Surface((700, 400))
            panel.set_alpha(160)
            panel.fill(AZUL_OSCURO)
            ventana.blit(panel, (50, 100))

            dibujar_texto("📜 Reglas del Juego 📜", fuente_titulo, BLANCO, 150)
            dibujar_texto("• Tienes 3 vidas.", fuente_texto, BLANCO, 230)
            dibujar_texto("• Contesta correctamente para avanzar.", fuente_texto, BLANCO, 270)
            dibujar_texto("• Cada error te quita una vida.", fuente_texto, BLANCO, 310)
            dibujar_texto("• Si pierdes todas tus vidas, pierdes el juego.", fuente_texto, BLANCO, 350)
            dibujar_texto("• Si respondes todas las preguntas, ¡ganas!", fuente_texto, BLANCO, 390)
            dibujar_texto("[ENTER] Volver al menú", fuente_pequena, BLANCO, 450)

        elif estado == "nombre":
            dibujar_texto("Ingresa tu nombre:", fuente_texto, BLANCO, 220)
            pygame.draw.rect(ventana, BLANCO, (250, 270, 300, 40), 2)
            dibujar_texto(texto_usuario, fuente_texto, BLANCO, 290)

        elif estado == "jugando":
            # Panel translúcido
            panel = pygame.Surface((700, 350))
            panel.set_alpha(150)
            panel.fill(AZUL_OSCURO)
            ventana.blit(panel, (50, 120))

            # --- Parte superior: nombre y vidas ---
            dibujar_texto(f"Jugador: {nombre_jugador}", fuente_pequena, BLANCO, 130)
            dibujar_vidas(vidas)

            # --- Cofre entre el nombre y la pregunta ---
            if mostrar_respuesta and "Correcto" in mensaje:
                ventana.blit(cofre_abierto, (ANCHO//2 - 75, 170))
            else:
                ventana.blit(cofre_cerrado, (ANCHO//2 - 75, 170))

            # --- Pregunta debajo del cofre ---
            if pregunta_actual:
                dibujar_texto(pregunta_actual, fuente_texto, BLANCO, 300)

            # --- Cuadro de texto para responder ---
            pygame.draw.rect(ventana, BLANCO, (200, 340, 400, 40), 2)
            dibujar_texto(texto_usuario, fuente_texto, BLANCO, 360)

            dibujar_texto("[ENTER] Confirmar", fuente_pequena, BLANCO, 410)
            dibujar_texto("[ESC] Salir al menú", fuente_pequena, BLANCO, 440)

            # --- Mensaje de resultado ---
            if mensaje:
                dibujar_texto(mensaje, fuente_texto, BLANCO, 500)

        elif estado == "ganador":
            dibujar_texto("🏆 ¡Felicidades, ganaste! 🏆", fuente_titulo, BLANCO, 250)
            dibujar_texto("[ENTER] Volver al menú", fuente_texto, BLANCO, 320)

        elif estado == "perdedor":
            dibujar_texto("💀 Te quedaste sin vidas 💀", fuente_titulo, BLANCO, 250)
            dibujar_texto("[ENTER] Volver al menú", fuente_texto, BLANCO, 320)

        pygame.display.flip()
        reloj.tick(30)

# --- Bucle principal ---
juego()


