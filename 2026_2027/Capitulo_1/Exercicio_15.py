import random

# 1.
numero_aleatorio = random.randint(1, 100)
tentativas = 0
acertou = False

while tentativas < 7 and not acertou:
	tentativa = int(input("Adivinhe o número: "))
	tentativas = tentativas + 1

	if tentativa == numero_aleatorio:
		acertou = True
		print("Acertou!")
	elif tentativa < numero_aleatorio:
		print("O número secreto e maior.")
	else:
		print("O número secreto e menor.")

if not acertou:
	print("Esgotou as tentativas. O número era", numero_aleatorio)

# 2.
numero_aleatorio = random.randint(1, 100)
tentativa_anterior = None
tentativas = 0
acertou = False

while not acertou:
	tentativa = int(input("Adivinhe o número: "))
	tentativas = tentativas + 1

	if tentativa == numero_aleatorio:
		acertou = True
		print("Acertou!")
	else:
		distancia = abs(numero_aleatorio - tentativa)

		if tentativa_anterior is None:
			print("Está a", distancia, "de distância.")
		elif distancia < tentativa_anterior:
			print("Está mais quente.")
		else:
			print("Está mais frio.")

		tentativa_anterior = distancia

# 3.
numero_minimo = 1
numero_maximo = 1000
tentativas = 0
resposta = ""

print("Pense num número entre 1 e 1000.")

while resposta != "certo":
	tentativa = (numero_minimo + numero_maximo) // 2
	tentativas = tentativas + 1
	print("O seu número e", tentativa, "?")
	resposta = input("Escreva maior, menor ou certo: ").lower()

	if resposta == "maior":
		numero_minimo = tentativa + 1
	elif resposta == "menor":
		numero_maximo = tentativa - 1

print("Acertei em", tentativas, "tentativas.")

