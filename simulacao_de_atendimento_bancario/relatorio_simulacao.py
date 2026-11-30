from simulacao import banco

def bancoo(exped=14400):
	total_c, tempo_m, tempo_e = banco(exped)
	print(f"Total de clientes atendidos: {total_c}")
	print(f"Tempo médio de epsera na fila: {tempo_m} min")
	print(f"Tempo extra de expediente: {tempo_e} min")
