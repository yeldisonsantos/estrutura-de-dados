from random import randint

def clienteChegou():
	return (randint(0, 30) == 0)

def transacao():
	match randint(0, 2):
		case 0:
			return 60
		case 1:
			return 90
		case 2:
			return 120
