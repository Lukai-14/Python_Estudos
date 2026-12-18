import time #Biblioteca de relogios, temporizadores e etc.
import pyautogui #biblioteca para tirar capturas de telas
import pygetwindow as gw #Biblioteca que consulta qual janela esta aberta no windows
import os #Para criar pastas

JanelaAnterior = ""
Contador = 1
os.makedirs("04.1_ResiduosGerados", exist_ok=True)

print("Monitorando troca de janelas... (Aperte Ctrl + C no terminal para parar)")

while(True):
    JanelaAtual = gw.getActiveWindow() #Pega a janela que esta aberta atualmente no computador 
   
    if JanelaAtual is not None:
        titulo = JanelaAtual.title
        #Dar o primeiro nome a janela
        
        if titulo != JanelaAnterior and titulo != "": #Só vai agir se a janela mudar e não estiver vazia;
            time.sleep(0.5)
            pyautogui.screenshot(f"04.1_ResiduosGerados/print_{Contador}.png")
           
            Contador += 1

            print(f"Nova janela detectada: {titulo}") #f = Uma forma de acelerar as coisas permitindo com que use {} dentro do texto ao inves de escrever "" + variavel
            JanelaAnterior = titulo 
            '''Por que usar titulo e não JanelaAtual?
            Basicamente a janela atual não guarda somente o titulo(string) ela tambem guarda posição X/Y, largura, altura e título. 
            por isso precisamos especificar o que queremos comparar, nesse caso, o titulo'''

        time.sleep(0.5)