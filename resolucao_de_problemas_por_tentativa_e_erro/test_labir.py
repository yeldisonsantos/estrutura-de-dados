import pytest
import labir
import resolucao
from enums import Marca

n = labir.n

def test_tamanho_labirinto():
    L = [[Marca.LIVRE for _ in range(n)] for _ in range(n)]
    assert len(L) == n
    assert all(len(linha) == n for linha in L)

def test_bordas_com_paredes():
    L = [[Marca.LIVRE for _ in range(n)] for _ in range(n)]
    labir.cria(L)
    assert all(L[0][i] == Marca.PAREDE for i in range(1,n))
    assert all(L[n-1][i] == Marca.PAREDE for i in range(n-1))
    assert all(L[i][0]==Marca.PAREDE for i in range(1,n))
    assert all(L[i][n-1] == Marca.PAREDE for i in range(1,n-1))

def test_saida_livre():
    L = [[Marca.LIVRE for _ in range(n)] for _ in range(n)]
    labir.cria(L)
    assert L[n-2][n-2] == Marca.LIVRE

if __name__ == "__main__":
    pytest.main(["-v"])
