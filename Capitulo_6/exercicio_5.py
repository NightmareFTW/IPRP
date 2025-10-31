import random

dado_1 = [1, 2, 3, 4, 5, 6]
dado_2 = [1, 2, 3, 4, 5, 6]
dummy = 0

lancamentos = int(input("Insira o número total de lançamentos: "))

for i in range(lancamentos):
    resultado_1 = random.choice(dado_1)
    resultado_2 = random.choice(dado_2)

    #print(f"Dado 1: {resultado_1}")
    #print(f"Dado 2: {resultado_2}")

    total_lancamento = resultado_1 + resultado_2

    print(f"Total do lançamento {i+1}:  {total_lancamento}")

    #A percentagem de vezes em que saiu uma soma par
   
    if(total_lancamento % 2 == 0):
        dummy = dummy + 1

percentagem_par = (dummy / lancamentos) * 100

print(f"A percentagem de somas pares é de: {percentagem_par}%")
