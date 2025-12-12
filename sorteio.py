
import random
import time
from datetime import datetime

print("Sorteio iniciando...")
time.sleep(2)


numero = random.randint(0 , 36 + 1)
agora = datetime.now()

print("Numero gerado: ", numero)
print("Horário: ", agora)

cor = random.randint(1,3)
if cor <= 1:
    print("Vermelho")

elif cor == 2:
    print("Verde")

else:
    print("Preto")

