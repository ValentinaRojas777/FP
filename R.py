from random import random
numero= random()
print(numero)
"palabra_aleatoria"
NOMBREDEARCHIVO="palabasingles.txt"
def cargar_Archivo():
    with open(NOMBREDEARCHIVO, "r",encoding="utf-8") as Archivo:
        return [linea.strip().upper() for linea in Archivo] 
def obtener_palabra_aleatoria(palabras):
    import random
    return random.choice(palabras)
total_palabras=cargar_Archivo()
palabra_aleatoria=obtener_palabra_aleatoria(total_palabras)
print(palabra_aleatoria)