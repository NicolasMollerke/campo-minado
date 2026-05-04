import random
import time
import os
from colorama import init, Fore

init(autoreset=True) #inicializa o colorama

jogo = []
apostas = []
pontos = 0
objetivo = 71 #numero de casas - numero de bombas

jogador = input("\nNome do Jogador: ")

def preenche_matriz():
    for i in range(9):
        jogo.append([])
        apostas.append([])
        for _ in range(9):
            jogo[i].append("🟢")
            apostas[i].append("❌")
    
    bombas = 0
    while bombas < 10:
        linha = random.randint(0, 8)
        coluna = random.randint(0, 8)

        if jogo[linha][coluna] != "💣":
            jogo[linha][coluna] = "💣"
            bombas += 1

preenche_matriz()
# print(jogo)
# print(apostas)

def mostra_apostas():
    os.system("cls")
    print("   1   2   3   4   5   6   7   8   9")
    for i in range(9):
        print(i+1, end="")
        for j in range(9):
            print(f" {apostas[i][j]} ", end="")
        print("\n")

# mostra_apostas()

def faz_aposta():
    while True:
        mostra_apostas()
        posicao = input(f"Coordenada (linha e coluna): ")
        if len(posicao) != 2:
            print("Informe 2 digitos")
            continue
        x = int(posicao[0])-1
        y = int(posicao[1])-1
        try:
            if apostas[x][y] == "❌":
                cont = verifica_vizinhos(x, y)
                print(f"{cont} cont")
                if jogo[x][y] == "💣":
                    apostas[x][y] = jogo[x][y]
                else:
                    if cont == 0:
                        revela_vizinhos(x, y)
                    apostas[x][y] = f" {cont}"
            else:
                print("Coordenada já foi utilizada")
                time.sleep(2)
        except IndexError:
            print("Coordenada inválida. Repita")
            time.sleep(2)
        
        return x, y

cont = 0

def verifica_vizinhos(x, y):
    cont = 0

    for l in range(-1, 2): #-1 até 1
        for c in range(-1, 2):
            v_x = x + l
            v_y = y + c
            if l == 0 and c == 0: #coordenada que o jogador passou
                continue
            if 0 <= v_x < 9 and 0 <= v_y < 9: #faz com que o a linha 9 não seja considerada vizinha da 1
                if jogo[v_x][v_y] == "💣":
                    cont += 1

    return cont

def revela_vizinhos(x, y):
    for l in range(-1, 2): #-1 até 1
        for c in range(-1, 2):
            v_x = x + l
            v_y = y + c
            if 0 <= v_x < 9 and 0 <= v_y < 9: #faz com que o a linha 9 não seja considerada vizinha da 1
                if apostas[v_x][v_y] == "❌": #impede loop infinito
                    cont = verifica_vizinhos(v_x, v_y)
                    apostas[v_x][v_y] = f" {cont}"
                    if cont == 0:
                        revela_vizinhos(v_x, v_y)

tempo_inicial = time.time()

def contar_abertas():
    abertas = 0
    for linha in apostas:
        for celula in linha:
            if celula != "❌" and celula != "💣":
                abertas += 1
    return abertas

while True:
    x, y = faz_aposta()
    mostra_apostas()

    if jogo[x][y] == "💣":
        pontos -= 30
        mostra_apostas()
        print(f"Opa... Você explodiu uma bomba! Pontuação Final: {pontos}")
        print("Seu jogo terminou.")
        break
    else: 
        cont = verifica_vizinhos(x, y)
        if cont == 0:
            pontos += 5
        elif 0 < cont < 3:
            pontos += 10
        else:
            pontos += 25 

    casas_abertas = contar_abertas()
    
    if casas_abertas == objetivo:
        mostra_apostas()
        print(Fore.GREEN + f"PARABÉNS! Você encontrou todos os espaços seguros!")
        print(f"Pontuação Final: {pontos}")
        break     

tempo_final = time.time()
duracao = int(tempo_final - tempo_inicial)

dados = []
if os.path.isfile("ranking.txt"):
    with open("ranking.txt", "r") as arq:
        dados = arq.readlines()

dados.append(f"{jogador};{pontos};{duracao}\n")

# with open("ranking.txt", "w") as arq:
#     for dado in dados:
#         arq.write(dado)

# modo "a+"" cria o arquivo se não existir
with open("ranking.txt", "a+") as arq:
    arq.write(f"{jogador};{pontos};{duracao}\n")

# ---- Rotina para classificar (Ranking)
ranking = sorted(dados, key=lambda x: (int(x.split(';')[1]), int(x.split(';')[2])*-1), reverse=True)

print()
print("="*43)
print(Fore.YELLOW + "---------< RANKING DOS JOGADORES >---------")
print("="*43)
print(Fore.CYAN + "Nº Nome do Jogador.........: Pontos Tempo.:")
        
posicao = 0        
for linha in ranking:
    partes = linha.split(";")    
    posicao += 1
    if partes[0] == jogador and int(partes[1]) == pontos and int(partes[2]) == duracao:    
        print(Fore.RED + f"{posicao:2d} {partes[0]:25s}   {int(partes[1]):2d}   {int(partes[2]):3d} seg")
    else:
        print(f"{posicao:2d} {partes[0]:25s}   {int(partes[1]):2d}   {int(partes[2]):3d} seg")
        