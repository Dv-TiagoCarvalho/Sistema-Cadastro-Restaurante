
import os

restaurantes =[{"nome": "Café" , "categoria" : " japonesa" , "ativo":False}, 
               {"nome": "Pizza" , "categoria" : " Italiana" , "ativo":True},
               {"nome": "Praça" , "categoria" : " japonesa" , "ativo":False}]



def limpar_tela():
    """Limpa o terminal no Windows (cls) e no Mac/Linux (clear)"""
    os.system("cls" if os.name == "nt" else "clear")


def exibir_nome_do_programa():
   ''' Exibe o nome estilizado do programa na tela '''

   print("""
░██████╗░█████╗░██████╗░░█████╗░██████╗░  ███████╗██╗░░██╗██████╗░██████╗░███████╗░██████╗░██████╗
██╔════╝██╔══██╗██╔══██╗██╔══██╗██╔══██╗  ██╔════╝╚██╗██╔╝██╔══██╗██╔══██╗██╔════╝██╔════╝██╔════╝
╚█████╗░███████║██████╦╝██║░░██║██████╔╝  █████╗░░░╚███╔╝░██████╔╝██████╔╝█████╗░░╚█████╗░╚█████╗░
░╚═══██╗██╔══██║██╔══██╗██║░░██║██╔══██╗  ██╔══╝░░░██╔██╗░██╔═══╝░██╔══██╗██╔══╝░░░╚═══██╗░╚═══██╗
██████╔╝██║░░██║██████╦╝╚█████╔╝██║░░██║  ███████╗██╔╝╚██╗██║░░░░░██║░░██║███████╗██████╔╝██████╔╝
╚═════╝░╚═╝░░╚═╝╚═════╝░░╚════╝░╚═╝░░╚═╝  ╚══════╝╚═╝░░╚═╝╚═╝░░░░░╚═╝░░╚═╝╚══════╝╚═════╝░╚═════╝░
      
      """)

def exibir_opcoes():
    """Essa função é responsavel por listar todos os opções disponiveis"""
    print("1-Cadastrar restaurante")
    print("2- Listar restaurante")
    print("3- Alternar estado restaurante")
    print("4- Sair\n")


def finalizar_app():
    ''' Exibe mensagem de finalização do aplicativo '''

    exibir_subtitulo('Finalizar App')

def voltar_menu_principal():
    """Essa função é responsavel por reiniciar o sitema para tela principal"""
    
    input("\nDigite Alguma tecla para voltar para o menu principal: ")
    main()




def exibir_subtitulo(texto):
    """Essa função é responsavel por limpar todo o programa e imprimir a mensagem inicial de cada função"""
    limpar_tela()
    linha = "*" * (len(texto))

    print(linha)
    print(texto)
    print(linha)
    print()



def opcao_invalida():
    """Essa função é responsavel por representar mensagem de erro"""
    print("Opção Inválida!!! \n")
    voltar_menu_principal()



def cadastras_novo_restaurante():
      """Essa função é responsavel por cadastrar novos restaurantes"""

      exibir_subtitulo("Casdastro de novos restaurantes")
      nome_restaurante = input("Digite o nome do restaurante que deseja cadastrar: ")
      categoria = input(f"Digite o nome da categoria do restaurante {nome_restaurante}: ")
      dados_do_restaurante = {"nome" : nome_restaurante , "categoria" : categoria, "ativo" :False}
      restaurantes.append(dados_do_restaurante)
      
      print(f"O restaurante {nome_restaurante} foi cadastrado com sucesso!!!\n")
      voltar_menu_principal()


def listar_restarantes():
    """Essa função é responsavel por listar todos os restaurantes"""

    exibir_subtitulo("Lista Restaurantes")
    print (f"{"Nome do restaurante".ljust(22)} | {" Categoria". ljust(29)}  |  Status ")

    for restaurante in restaurantes:
        nome_restaurante = restaurante ["nome"]
        categoria = restaurante ["categoria"]
        ativo = "ativo" if restaurante ["ativo"] else "Desativado"
        print(f"- {nome_restaurante.ljust(20)} | {categoria.ljust(29)}  |  {ativo}")

    voltar_menu_principal()


def alternar_estado_restaurante():
    """Essa função é responsavel por validar e laterar o estado do restaurante TRUE/FALSE"""

    exibir_subtitulo("Alternando estado do restaurante")
    nome_restaurante = input("Digite o nome do restaurante que deseja alterar o estado: ")
    restaurante_encontrado = False
    
    for restaurante in restaurantes:
        if nome_restaurante == restaurante["nome"]:
            restaurante_encontrado = True
            restaurante["ativo"] = not restaurante["ativo"]
            mensagem = f"O Restaurante {nome_restaurante} foi ativado com sucesso" if restaurante ["ativo"] else f"O Restaurante {nome_restaurante} foi desativado com sucesso"
            print(mensagem)

    if not restaurante_encontrado:
        print("O restaurante não foi encontrado")

    voltar_menu_principal()


def escolher_opcao():
    """Essa função é responsavel por organizar todas as opções do menu de escolha"""

    try:
        opcao_escolhida = int(input("Escolha uma Opção: " ))
        opcao_escolhida = int (opcao_escolhida)

        if opcao_escolhida == 1:
         cadastras_novo_restaurante()

        elif opcao_escolhida == 2:
            listar_restarantes()

        elif opcao_escolhida == 3:
             alternar_estado_restaurante()

        elif opcao_escolhida == 4:
            print("Finalizar Programa")  
            finalizar_app()

        else:
            opcao_invalida()

    except ValueError:
        opcao_invalida()

def main():
       """Essa função é responsavel por iniciar o codigo"""
       limpar_tela()
       exibir_nome_do_programa()
       exibir_opcoes()
       escolher_opcao()

if __name__ == "__main__":
    main()
