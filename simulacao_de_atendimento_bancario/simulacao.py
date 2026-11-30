from fila import Fila
from operacoes import clienteChegou, transacao

def banco(ff):
	fim = ff #tempo de expediente
	g = list(range(3)) #guinches
	F = Fila() #fila

	c = 0 # cronometro
	t = 0 # total de clientes
	e = 0 # total de espera

	for i in range(3):
		g[i] = 0
	while (c<fim) or (not F.vazia()):
		if clienteChegou() and (c<fim):
			F.enfileirar(c)
		for i in range(3):
			if (g[i]==0) and (not F.vazia()):
				e += (c-F.desenfileirar())/60
				g[i] = transacao()
				t += 1
		for i in range(3):
			if g[i] > 0:
				g[i] -= 1
		c += 1

	return t, f"{e/t:.2f}", f"{(c-fim)/60:.2f}"
