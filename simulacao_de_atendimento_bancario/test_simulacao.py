import simulacao as at
import pytest

def test_clientechegou_vf():
	assert type(at.clienteChegou()) is bool

def test_transacao():
    resultados = []
    for i in range(100):
        resultados.append(at.transacao())
    assert 60 in resultados
    assert 90 in resultados
    assert 120 in resultados

if __name__ == "__main__":
	pytest.main(["-v"])
