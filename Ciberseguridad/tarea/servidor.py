import socket
import ssl

HOST = '192.168.12.11'  # Tu IP local o la de tu máquina servidor
PORT = 4001

# Configurar el contexto TLS para el servidor
contexto = ssl.SSLContext(ssl.PROTOCOL_TLS_SERVER)
# Carga el certificado y la llave privada que genera tu certificado.py
contexto.load_cert_chain(certfile='certificado.pem', keyfile='private.pem')

with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as servidor:
    servidor.bind((HOST, PORT))
    servidor.listen(1)
    print("Esperando conexión segura del cliente TLS...")

    conexion, direccion = servidor.accept()
    print(f"¡Conexión establecida desde la IP: {direccion}!")

    with conexion:
        # Envolvemos el socket tradicional con TLS (modo servidor)
        with contexto.wrap_socket(conexion, server_side=True) as cliente_seguro:
            print('Conexión segura establecida. Versión:', cliente_seguro.version())

            # Leemos el mensaje enviado por el cliente de forma segura
            with cliente_seguro.makefile('rb') as entrada:
                linea = entrada.readline().decode('utf-8')
                mensaje = linea.removesuffix('\n').removesuffix('\r')

            print("Mensaje recibido del cliente:", mensaje)