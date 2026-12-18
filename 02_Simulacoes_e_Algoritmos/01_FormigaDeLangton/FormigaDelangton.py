#print(" " * espacos + "X" * qtd_x)

## MAPA
#for _ in range(30): #Comp o numero não importa, usamso _ no lugar de cont
 #   print("." * 60)
mapa = []  # crio uma lista, necessária para mexer na memória
#Declaranod linhas e colunas


# primeiro for apenas cria o mapa na memória
for _ in range(30):
    mapa.append(["."] * 60)  # Agora temos 30 listas com 60 pontos

#Coordenadas de incio da formiga
y = 14
x = 29

#imprimir formiga sem fuder com a maldita dessa memoria desgraçada, ja que as coordenadas 
#continuam sendo . e o desgraçado dessa memoria não enche o saco ja que if é memoria 
# temporaria

for linhas in range(30):
    texto = ""
    for colunas in range(60):
        if(colunas == x and linhas == y):
            texto += "P"

        else:
            texto += mapa[linhas][colunas]
    #desenhador
    print(texto)


N = 0
O = 1
S = 2
L = 3
Diratual = N

for _ in range(10):
    celula = mapa[y][x]

    if celula == ".":
        mapa[y][x] = "#"
        Diratual = (Diratual + 1) % 4
    else:
        mapa[y][x] = "."
        Diratual = (Diratual - 1) % 4

    if Diratual == N:
        y -= 1
    elif Diratual == O:
        x -= 1
    elif Diratual == S:
        y += 1
    else:
        x += 1

texto = ""
for linhas in range(30):
    texto = ""
    for colunas in range(60):
        if colunas == x and linhas == y:
            texto += "P"
        else:
            texto += mapa[linhas][colunas]
    print(texto)


    