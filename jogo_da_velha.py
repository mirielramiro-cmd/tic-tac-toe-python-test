import tkinter as tk
import random
#Criando janela
janela = tk.Tk()
janela.title('Jogo da velha')
janela.geometry('640x480')
visor = tk.Frame(janela)
jogo = tk.Frame(janela)
resetar = tk.Frame(janela)
visor.pack()
jogo.pack()
resetar.pack()
visor_mensagem = tk.Label(visor, text='')
visor_mensagem.pack(pady= 35)
#Varíaveis
botoes = []
jogadas = [0,1,2,3,4,5,6,7,8]
vitorias= [
    [0,1,2],[3,4,5],[6,7,8], #Linha
    [0,3,6],[1,4,7],[2,5,8], # Coluna
    [0,4,8],[2,4,6] # Diagonal
]
jogador = []
maquina = []
#Funções
def verificar(lista):
    global vitorias
    for j in range(len(vitorias)):
        c = set(vitorias[j]).issubset(set(lista))
        if c == True:
            return True
    else:
        return False

def main(i):
    global botoes, botao
    if len(jogadas) > 0:
        if i in jogadas:
            botoes[i].config(text='X')
            jogadas.remove(i)
            jogador.append(i)
            if verificar(jogador) == True:
                visor_mensagem.config(text='Vitória do Jogador!')
                for j in range(len(botoes)):
                    botoes[j].config(command=encerrar)
            elif len(jogadas) > 0:
                m = random.choice(jogadas)
                jogadas.remove(m)
                maquina.append(m)
                botoes[m].config(text='O')
                if verificar(maquina) == True:
                    visor_mensagem.config(text='Vitória da Máquina!')
                    for j in range(len(botoes)):
                        botoes[j].config(command=encerrar)
            else:
                visor_mensagem.config(text='Empate!')
                for j in range(len(botoes)):
                    botoes[j].config(command = encerrar)

def encerrar():
    pass

def reset():
    global jogador, maquina, jogadas, botoes, botao
    jogadas = [0,1,2,3,4,5,6,7,8]
    jogador = []
    maquina= []
    for j in range(9):
        botoes[j].config(text = '', command= lambda j=j:main(j))
    visor_mensagem.config(text='')
#Botões
for i in range(9):
    botao =  tk.Button(jogo, text= '', command = lambda i=i: main(i), width = 20, height= 5)
    botao.grid(row = i//3, column = i%3)
    botoes.append(botao)

play_again = tk.Button(resetar, text='Jogar de novo', command = reset)
play_again.pack()

janela.mainloop()
