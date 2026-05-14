import socket
import threading

cliente = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
cliente.connect(('127.0.0.1', 65432))

def enviar_mensaje():
    while True:
        mensaje = input("cliente: ")
        if mensaje == "salir":
            break
        cliente.send(mensaje.encode())

def recibir_mensaje():
    while True:
        mensaje = cliente.recv(1024)
        if not mensaje:
            break
        print(f"Servidor: {mensaje.decode()}")

hilo_enviar = threading.Thread(target=enviar_mensaje)
hilo_enviar.start()

hilo_recibir = threading.Thread(target=recibir_mensaje)
hilo_recibir.start()