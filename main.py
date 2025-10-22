# Chatbot básico para Bercamota - Cosmética Natural y Energética

# Leer productos desde el archivo
productos = {}
with open("inputs/productos.txt", "r", encoding="utf-8") as f:
    producto = None
    for line in f:
        line = line.strip()
        if not line:
            continue
        if line.startswith("Producto:"):
            producto = line.split(":", 1)[1].strip()
            productos[producto] = {"beneficios": "", "usos": "", "precauciones": ""}
        elif line.startswith("Beneficios:"):
            productos[producto]["beneficios"] = line.split(":", 1)[1].strip()
        elif line.startswith("Usos:"):
            productos[producto]["usos"] = line.split(":", 1)[1].strip()
        elif line.startswith("Precauciones:"):
            productos[producto]["precauciones"] = line.split(":", 1)[1].strip()

# Función para responder preguntas
def responder_pregunta(sentencia):
    texto = sentencia.lower()
    for producto in productos:
        if producto.lower() in texto:
            info = productos[producto]
            return (f"Producto: {producto}\n"
                    f"Beneficios: {info['beneficios']}\n"
                    f"Usos: {info['usos']}\n"
                    f"Precauciones: {info['precauciones']}")
    return "Lo siento, no tengo información sobre ese producto."

# Chat interactivo
print("Hola! Soy el chatbot de Bercamota.")
print("Pregúntame sobre nuestros productos o escribe 'salir' para terminar.\n")

while True:
    entrada = input("Tú: ")
    if entrada.lower() in ["salir", "adiós", "chao"]:
        print("Bot: ¡Hasta luego! Que tengas un día en equilibrio.")
        break
    respuesta = responder_pregunta(entrada)
    print("Bot:", respuesta)
# -*- coding: utf-8 -*-
# Chatbot básico para Bercamota - Cosmética Natural y Energética

# Leer productos desde el archivo
productos = {}
with open("inputs/productos.txt", "r", encoding="utf-8") as f:
    producto = None
    for line in f:
        line = line.strip()
        if not line:
            continue
        if line.startswith("Producto:"):
            producto = line.split(":", 1)[1].strip()
            productos[producto] = {"beneficios": "", "usos": "", "precauciones": ""}
        elif line.startswith("Beneficios:"):
            productos[producto]["beneficios"] = line.split(":", 1)[1].strip()
        elif line.startswith("Usos:"):
            productos[producto]["usos"] = line.split(":", 1)[1].strip()
