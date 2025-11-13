import socket
import threading

clientes = []

def broadcast(mensagem, remetente):
    for cliente in clientes:
        if cliente != remetente:
            try:
                cliente.send(mensagem.encode('utf-8'))
            except:
                clientes.remove(cliente)
                cliente.close()

def handle_client(cliente, endereco):
    print(f"Conexão estabelecida com {endereco}")
    while True:
        try:
            mensagem = cliente.recv(1024).decode('utf-8')
            if not mensagem:
                break
            print(f"Mensagem de {endereco}: {mensagem}")
            broadcast(mensagem, cliente)
        except:
            break
    print(f"Conexão encerrada com {endereco}")
    clientes.remove(cliente)
    cliente.close()

def main():
    servidor = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    servidor.bind(('0.0.0.0', 5000))
    servidor.listen(5)
    print("Servidor iniciado e aguardando conexões...")
    
    while True:
        cliente, endereco = servidor.accept()
        clientes.append(cliente)
        print(f"Cliente conectado: {endereco}")
        thread = threading.Thread(target=handle_client, args=(cliente, endereco))
        thread.start()
        
if __name__ == "__main__":
    main()