import xmlrpc.client
def main():
    servidor = xmlrpc.client.ServerProxy("http://localhost:8000/")
    
    while True:
        print("Bem-vindo à calculadora RPC!")
        print("Escolha uma operação:")
        print("1. Soma")
        print("2. Subtração")
        print("3. Multiplicação")
        print("4. Divisão")
        print("5. Sair")
        
        op = input("Digite o número da operação desejada: ")
        if op == '5':
            print("Encerrando a calculadora. Até mais!")
            break
        a = float(input("Digite o primeiro número: "))
        b = float(input("Digite o segundo número: "))   
        if op == '1':
            resultado = servidor.soma(a, b)
            print(f"Resultado: {resultado}")
        elif op == '2':
            resultado = servidor.subtracao(a, b)
            print(f"Resultado: {resultado}")
        elif op == '3':
            resultado = servidor.multiplicacao(a, b)
            print(f"Resultado: {resultado}")
        elif op == '4':
            resultado = servidor.divisao(a, b)
            print(f"Resultado: {resultado}")
        else:
            print("Operação inválida. Tente novamente.")
            
            
if __name__ == "__main__":
    main()