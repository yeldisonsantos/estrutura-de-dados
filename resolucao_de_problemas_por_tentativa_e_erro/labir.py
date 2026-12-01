from enums import Marca, Objeto, n
from random import randint
from time import sleep

def gotoxy(x, y):
    print(f"\033[{y};{x}H", end="", flush=True)
def clrscr():
    print("\033[2J\033[H", end="", flush=True)

def cria(L):
    for i in range(n):
        L[0][i] = Marca.PAREDE
        L[n-1][i] = Marca.PAREDE
        L[i][0] = Marca.PAREDE
        L[i][n-1] = Marca.PAREDE

    for i in range(2, n-1):
        for j in range(2, n-1):
            if randint(0, 3) == 0:
                L[i][j] = Marca.PAREDE
            else:
                L[i][j] = Marca.LIVRE

    L[2][2] = Marca.LIVRE
    L[n-2][n-2] = Marca.LIVRE

def exibe(x, y, L):
    gotoxy(1, 1)
    for i in range(n):
        linha = ""
        for j in range(n):
            if (x==i) and (y==j):
                linha += chr(Objeto.RATO) + " "
            elif i == n-1 and j == n-2: # pra corrigir a saida (n-2 e n-2 dava bug)
                linha += "  "
            else:
                match L[i][j]:
                    case Marca.LIVRE:
                        linha += "  "
                    case Marca.PAREDE:
                        linha += chr(Objeto.PAREDE) + " "
                    case Marca.VISITADA:
                        linha += chr(Objeto.VISITADA) + " "
                    case Marca.BECO:
                        linha += chr(Objeto.BECO) + " "
        print(linha)
    sleep(0.1)
