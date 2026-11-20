import math
import string


def calcular_entropia(contrasena):
    # Determinar el tamaño del conjunto de caracteres (pool)
    pool = 0
    if any(c in string.ascii_lowercase for c in contrasena):
        pool += 26
    if any(c in string.ascii_uppercase for c in contrasena):
        pool += 26
    if any(c in string.digits for c in contrasena):
        pool += 10
    if any(c in string.punctuation for c in contrasena):
        pool += 32

    if pool == 0 or len(contrasena) == 0:
        return 0

    # Fórmula de entropía: E = L * log2(R)
    entropia = len(contrasena) * math.log2(pool)
    return round(entropia, 2)


# Ejecución del programa
pwd = input("Ingresa una contraseña para analizar su seguridad: ")
bits = calcular_entropia(pwd)

print(f"\nEntropía estimada: {bits} bits")

if bits < 40:
    print("Nivel de seguridad: Débil 🔴")
elif bits < 60:
    print("Nivel de seguridad: Moderado 🟡")
else:
    print("Nivel de seguridad: Fuerte 🟢")