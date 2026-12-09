import socket
import ssl

HOST = '192.168.12.8'  
PORT = 4001

contexto = ssl.create_default_context(
    purpose=ssl.Purpose.SERVER_AUTH,  
    cafile='certificado.crt'
)

try:
    with socket.create_connection((HOST, PORT)) as conexion:
        with contexto.wrap_socket(
            conexion,
            server_hostname='localhost' 
        ) as cliente:
            print('Conexión realizada con servidor TLS')
            mensaje = 'conexsión segura......\n'  
            cliente.sendall(mensaje.encode('utf-8'))

            print("Mensaje enviado al servidor TLS")

except Exception as e:
    print("Error al conectar con el servidor TLS:", e)