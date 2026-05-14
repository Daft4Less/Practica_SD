import socket
import threading

HOST = '127.0.0.1'
PORT = 65432

cliente = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
cliente.connect((HOST, PORT))

def recibir():
    while True:
        try:
            mensaje = cliente.recv(1024).decode()

            if not mensaje:
                break

            print("\nCliente 2: " + mensaje)

        except:
            print("Conexión cerrada.")
            cliente.close()
            break

# Enviar mensajes
def escribir():
    while True:
        mensaje = input()

        cliente.send(mensaje.encode())

        if mensaje.upper() == "SALIR":
            cliente.close()
            break

thread_recibir = threading.Thread(target=recibir)
thread_recibir.start()

thread_escribir = threading.Thread(target=escribir)
thread_escribir.start()