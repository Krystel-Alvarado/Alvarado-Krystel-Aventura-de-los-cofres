# logica.py
import random

juego_global = {}

def iniciar_juego():
    preguntas = [
        ("¿Cuál es la capital de Francia?", "paris"),
        ("¿Cuánto es 5 + 7?", "12"),
        ("¿Qué planeta es conocido como el planeta rojo?", "marte"),
        ("¿Cuánto es 9 × 3?", "27"),
        ("¿En qué continente está Egipto?", "africa"),
    ]
    random.shuffle(preguntas)
    juego_global["preguntas"] = preguntas
    juego_global["indice"] = 0
    juego_global["vidas"] = 3
    return juego_global

def obtener_pregunta():
    if juego_global["indice"] < len(juego_global["preguntas"]):
        return juego_global["preguntas"][juego_global["indice"]][0]
    return None

def verificar_respuesta(respuesta):
    # Si ya no hay más preguntas
    if juego_global["indice"] >= len(juego_global["preguntas"]):
        return "fin", False, None

    correcta = juego_global["preguntas"][juego_global["indice"]][1]

    if respuesta.lower().strip() == correcta.lower():
        juego_global["indice"] += 1
        if juego_global["indice"] >= len(juego_global["preguntas"]):
            return "fin", True, correcta
        return "correcto", True, correcta
    else:
        juego_global["vidas"] -= 1
        juego_global["indice"] += 1
        if juego_global["vidas"] <= 0:
            return "sin_vidas", False, correcta
        if juego_global["indice"] >= len(juego_global["preguntas"]):
            return "fin", False, correcta
        return "incorrecto", False, correcta


