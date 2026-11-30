from pilha import Pilha
from labir import exibe
from enums import Marca, n

def sai(L) -> bool:
    P = Pilha()
    i = 2
    j = 2
    while True:
        if (i == n - 2) and (j == n - 2):
            exibe(i, j, L)
            return True
        L[i][j] = Marca.VISITADA
        if L[i][j+1] == Marca.LIVRE:
            P.empilhar(i*100+j)
            j += 1
        elif L[i+1][j] == Marca.LIVRE:
            P.empilhar(i*100+j)
            i += 1
        elif L[i][j-1] == Marca.LIVRE:
            P.empilhar(i*100+j)
            j -= 1
        elif L[i-1][j] == Marca.LIVRE:
            P.empilhar(i*100+j)
            i -= 1
        elif P.vazia():
            return False
        else:
            L[i][j] = Marca.BECO
            posicao = P.desempilhar()
            i = posicao // 100
            j = posicao % 100
        exibe(i, j, L)
