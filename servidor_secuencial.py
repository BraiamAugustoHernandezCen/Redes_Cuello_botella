import socket
import time

# Crear el socket del servidor
servidor = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
servidor.bind(('localhost', 8000))
servidor.listen(1)

print("Servidor secuencial escuchando en puerto 8000...")

while True:
    cliente_socket, direccion = servidor.accept()
    print(f"Cliente conectado: {direccion}")
    
    print("Procesando... (10 segundos)")
    time.sleep(10)  # Simulación de trabajo pesado
    
    cliente_socket.send(b"Respuesta del servidor lista!\n")
    cliente_socket.close()
    print(f"Cliente {direccion} atendido y desconectado.")