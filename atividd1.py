#Fazer o usuario escolher um limite de numeros para gerar um sorteio
#Ex: de 1 a 100 = numero aleatório

import random
import time
from datetime import datetime

print("Sorteio iniciando...")
time.sleep(2)

num1 = int(input("Digite o primeiro número: "))
num2 = int(input("Digite o segundo número: "))

numero = random.randint(num1 , num2 + 1)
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
