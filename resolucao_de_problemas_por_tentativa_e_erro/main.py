from labir import cria, clrscr
from resolucao import sai
from enums import Marca, n

def labirinto():
    L = [[Marca.LIVRE for _ in range(n)] for _ in range(n)]
    while True:
        clrscr()
        cria(L)
        if sai(L):
            print("Saida encontrada")
        else:
            print("Nao ha saida")
        break

if __name__ == "__main__":
    labirinto()
