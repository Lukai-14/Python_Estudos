'''//3. Seletor Modular de Letras de Música
Desenvolva um sistema em Python composto por um programa principal (main.py) e um armazenamento externo para as letras (um módulo secundário musicas.py ou arquivos .txt individuais) contendo o catálogo de 4 músicas à sua escolha.

Requisitos:

As letras não devem estar escritas diretamente no código do arquivo principal (main.py).

O programa principal deve exibir um menu interativo no terminal listando as 4 músicas disponíveis (e uma opção para sair).

Ao selecionar uma das opções, o programa deve buscar a letra correspondente no local separado e exibi-la formatada na tela.

O sistema deve tratar entradas inválidas (números fora do menu) e permitir novas consultas até que o usuário escolha encerrar. '''

while(True):

    print("00-Sair")
    print("01-Confine El Mundo - Neko")
    print("02-Egocentrismo-Zeus")
    print("03-Hipnose perfeita-Enygma")
    print("04-Impecavel-Markin")
    seletor = int(input("Selecione qual musica deseja ver a letra:"))


    match seletor:
        case 1:
            print("Carregando música 1...")

            with open("Recursos/ConfineElMundo(Ulquiorra)_Neko.txt", "r", encoding="utf-8") as CEMNeko:
                conteudo = CEMNeko.read()

            print(conteudo)
        
        case 2:
            print("Carregando música 2...")

            with open("Recursos/Egocentrismo_Zeus.txt", "r", encoding="utf-8") as EGOZeus:
                conteudo = EGOZeus.read()

            print(conteudo)
            
        case 3:
            print("Carregando música 3...")

            with open ("Recursos/HipnosePerfeita(AIzen)_Enygma.txt", "r", encoding="utf-8") as HIPEnygma:
                conteudo = HIPEnygma.read()
            
            print(conteudo)
        
        case 4:
            print("Carregando música 4...")

            with open("Recursos/Impecavel(ItoshiSae)_Markin.txt", "r", encoding="utf-8") as IMPMarkin:
                conteudo = IMPMarkin.read()
            
            print(conteudo)
        
        case 0:
            print("Saindo...")
            break
        case _:  # Esse underscore "_" é o 'default' do C/Java
            print("Opção inválida!")
            