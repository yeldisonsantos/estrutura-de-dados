from enum import Enum, IntEnum

n = 15

class Marca(Enum):
        LIVRE = 1
        PAREDE = 2
        VISITADA = 3
        BECO = 4

class Objeto(IntEnum): # enum dos emojis/simbolos que aparecerao no print
        RATO = 9786
        PAREDE = 9608
        VISITADA = 8226
        BECO = 10303
