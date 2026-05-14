import socket
import threading
from datetime import datetime

HOST = '127.0.0.1'
PORT = 65432

clientes = []


def broadcast(mensaje, cliente_emisor):
    for cliente in clientes:
        if cliente != cliente_emisor:
            try:
                cliente.send(mensaje)
            except:
                clientes.remove(cliente)


def manejar_cliente(conexion, direccion):
    print(f"[NUEVA CONEXIÓN] {direccion} conectado.")

    while True:
        try:
            data = conexion.recv(1024)

            
            if not data:
                break

            mensaje = data.decode()

            timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

            print(f"[{timestamp}] {direccion[0]}:{direccion[1]} → '{mensaje}'")

            
            if mensaje.upper() == "SALIR":
                print(f"{direccion} se desconectó.")
                break

            broadcast(f"{direccion[0]}:{direccion[1]} dice: {mensaje}".encode(), conexion)

        except:
            break

    clientes.remove(conexion)
    conexion.close()

server = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
server.bind((HOST, PORT))
server.listen()

print(f"Servidor escuchando en {HOST}:{PORT}")

while True:
    conn, addr = server.accept()

    clientes.append(conn)

    hilo = threading.Thread(target=manejar_cliente, args=(conn, addr))
    hilo.start()