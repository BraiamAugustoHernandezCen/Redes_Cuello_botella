import socket
import threading
import time

def atender_cliente(cliente_socket, direccion):
    print(f"[Hilo] Atendiendo a {direccion}...")
    time.sleep(10)  # Simulación de trabajo pesado
    cliente_socket.send(b"Respuesta del servidor lista!\n")
    cliente_socket.close()
    print(f"[Hilo] Cliente {direccion} atendido y desconectado.")

# Crear el socket del servidor
servidor = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
servidor.bind(('localhost', 8000))
servidor.listen(5)

print("Servidor concurrente escuchando en puerto 8000...")

while True:
    cliente_socket, direccion = servidor.accept()
    print(f"Conexión recibida de {direccion} — creando hilo...")
    hilo = threading.Thread(target=atender_cliente, args=(cliente_socket, direccion))
    hilo.start()