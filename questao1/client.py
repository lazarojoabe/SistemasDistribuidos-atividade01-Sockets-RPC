import socket
import threading

def receber_mensagens(cliente):
    while True:
        try:
            mensagem = cliente.recv(1024).decode('utf-8')
            if mensagem:
                print(mensagem)
            else:
                break
        except:
            break

def main():
    cliente = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    cliente.connect(('127.0.0.1', 5000))
    
    nome = input("Digite seu nome: ")
    thread = threading.Thread(target=receber_mensagens, args=(cliente,))
    thread.start()
    
    while True:
        mensagem = input()
        if mensagem.lower() == 'sair':
            break
        cliente.send(f"{nome}: {mensagem}".encode('utf-8'))
        
if __name__ == "__main__":
    main()
                     