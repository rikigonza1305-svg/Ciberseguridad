def encriptar(texto, clave):
    resultado = ""
    clave_repetida = (clave * (len(texto) // len(clave) + 1))[:len(texto)]

    for i in range(len(texto)):
        if texto[i].isalpha():
            desplazamiento = ord(clave_repetida[i].lower()) - ord('a')
            if texto[i].isupper():
                resultado += chr((ord(texto[i]) - ord('A') + desplazamiento) % 26 + ord('A'))
            else:
                resultado += chr((ord(texto[i]) - ord('a') + desplazamiento) % 26 + ord('a'))
        else:
            resultado += texto[i]

    return resultado


def desencriptar(texto, clave):
    resultado = ""
    clave_repetida = (clave * (len(texto) // len(clave) + 1))[:len(texto)]

    for i in range(len(texto)):
        if texto[i].isalpha():
            desplazamiento = ord(clave_repetida[i].lower()) - ord('a')
            if texto[i].isupper():
                resultado += chr((ord(texto[i]) - ord('A') - desplazamiento) % 26 + ord('A'))
            else:
                resultado += chr((ord(texto[i]) - ord('a') - desplazamiento) % 26 + ord('a'))
        else:
            resultado += texto[i]

    return resultado


if __name__ == '__main__':
    while True:
        print("\n--- Elige una opcion ---")
        print("1. Encriptar")
        print("2. Desencriptar")
        print("3. Salir")
        opcion = input("Elige una opcion: ")

        if opcion == "1":
            mensaje = input("Dame el mensaje a encriptar: ")
            clave = input("Dame la clave de encriptamiento: ")
            mensaje_encriptado = encriptar(mensaje, clave)
            print("Mensaje encriptado:", mensaje_encriptado)

        elif opcion == "2":
            mensaje = input("Dame el mensaje a desencriptar: ")
            clave = input("Dame la clave de desencriptamiento: ")
            mensaje_desencriptado = desencriptar(mensaje, clave)
            print("Mensaje desencriptado:", mensaje_desencriptado)

        elif opcion == "3":
            print("Saliendo...")
            break

        else:
            print("Opcion no valida")