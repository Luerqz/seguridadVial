import difflib
import random

# Frases motivadoras
frases_inicio = [
    "Buena pregunta.",
    "Excelente, eso es importante saberlo.",
    "Qué bien que quieras aprender sobre esto.",
    "Es una muy buena pregunta."
]

frases_final = [
    "Sigue aprendiendo, vas por buen camino.",
    "Conocer esto te ayuda a ser un mejor conductor.",
    "La seguridad vial empieza con este tipo de conocimientos.",
    "Continúa así, estás haciendo un gran esfuerzo por aprender."
]

# Saludos
saludos = ["hola", "buenas", "buenos días", "buenas tardes", "buenas noches"]

# Despedidas y agradecimientos
despedidas = ["adios", "adiós", "chao", "hasta luego", "nos vemos", "gracias", "muchas gracias"]

# Base de conocimiento
base_conocimiento = [
    {
        "tema": "Señales de tránsito",
        "entradas": [
            {
                "subtema": "Señales preventivas",
                "patrones": [
                    "¿Qué significan las señales amarillas?",
                    "¿Para qué sirven las señales preventivas?",
                    "¿Qué indican las señales de advertencia en carretera?",
                    "¿Por qué hay señales en color amarillo en la vía?"
                ],
                "respuesta": "Las señales preventivas advierten sobre posibles riesgos en la vía, como curvas, intersecciones u obras."
            }
        ]
    }
]

# Función para encontrar respuesta
def buscar_respuesta(pregunta):
    pregunta_lower = pregunta.lower()

    # 👋 Saludo
    for saludo in saludos:
        if saludo in pregunta_lower:
            return "Hola, estoy aquí para ayudarte con temas de educación vial. Puedes hacerme cualquier pregunta relacionada con tránsito."

    # 👋 Despedida o agradecimiento
    for palabra in despedidas:
        if palabra in pregunta_lower:
            return "Fue un gusto ayudarte. Continúa aprendiendo y conduciendo con responsabilidad."

    mejor_puntaje = 0
    mejor_respuesta = None

    for tema in base_conocimiento:
        for entrada in tema["entradas"]:
            for patron in entrada["patrones"]:
                similitud = difflib.SequenceMatcher(
                    None, pregunta_lower, patron.lower()
                ).ratio()
                
                if similitud > mejor_puntaje:
                    mejor_puntaje = similitud
                    mejor_respuesta = entrada["respuesta"]

    # Si no encuentra buena coincidencia
    if mejor_puntaje < 0.6:
        return "No tengo información sobre esa pregunta dentro de mi base de conocimiento. Puedes intentar con otra relacionada con tránsito."

    # Respuesta amable
    inicio = random.choice(frases_inicio)
    final = random.choice(frases_final)

    return f"{inicio}\n{mejor_respuesta}\n{final}"

# Chat
print("Chatbot de Educación Vial")
print("Escribe 'salir' para terminar.\n")

while True:
    pregunta = input("Tú: ")

    if pregunta.lower() == "salir":
        print("Bot: Fue un gusto ayudarte. Continúa aprendiendo y conduciendo con responsabilidad.")
        break

    respuesta = buscar_respuesta(pregunta)
    print("Bot:", respuesta)