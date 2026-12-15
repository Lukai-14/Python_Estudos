#print(" " * espacos + "X" * qtd_x)

## MAPA
#for _ in range(30): #Comp o numero não importa, usamso _ no lugar de cont
 #   print("." * 60)
mapa = [] #crio uma lista, necessaria para mexer na memoria

#primeiro for apenas cria o mapa na memoria
for _ in range(30):
    mapa.append(["."] * 60) #Agora temos 30 listas com 60 pontos

#cria o mapa linha a linha, permitindo poder atualizar
for linha in mapa:
    print("".join(linha))

    