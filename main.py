import os
from eventos import cadastrar_evento, carregar_eventos, buscar_por_cidade, listar_eventos, buscar_por_tipo

def limpar_terminal():
    os.system("cls" if os.name == 'nt' else 'clear')

def menu():
    print("\n=== Catálogo de Eventos ===")
    print("1 - Cadastrar evento")
    print("2 - Listar eventos")
    print("3 - Buscar por cidade")
    print("4 - Buscar por tipo")
    print("5 - Sair")
    
def executar():
    eventos = carregar_eventos()
    while True:
        menu()
        opcao = input("Escolha uma opção: ")
        if opcao == '1':
            limpar_terminal()
            cadastrar_evento(eventos)
        elif opcao == '2':
            limpar_terminal()
            listar_eventos(eventos)
        elif opcao == '3':
            limpar_terminal()
            buscar_por_cidade(eventos)
        elif opcao == '4':
            limpar_terminal()
            buscar_por_tipo(eventos)
        elif opcao == '5':
            print("Encerrando programa...")
            break
        else:
            limpar_terminal()
            print("Opção inválida.\n")

if __name__ == "__main__":
    executar()