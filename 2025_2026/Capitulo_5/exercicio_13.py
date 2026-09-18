import matplotlib.pyplot as plt

# Função para calcular o número harmónico
def numero_harmonico(n):
    soma = 0
    for i in range(1, n + 1):
        soma = soma + 1/i
    return soma

# Pedir ao utilizador o limite
limite = int(input("Qual é o limite n? "))

# Criar listas para guardar os valores
valores_n = []
valores_harmonicos = []

# Calcular os números harmónicos
for n in range(1, limite + 1):
    valores_n.append(n)
    h_n = numero_harmonico(n)
    valores_harmonicos.append(h_n)

# Fazer o gráfico
plt.plot(valores_n, valores_harmonicos)
plt.xlabel("n")
plt.ylabel("Hn")
plt.title("Números Harmónicos")
plt.show()

# Mostrar alguns valores
print("Primeiros números harmónicos:")
for i in range(1, 11):
    if i <= limite:
        h = numero_harmonico(i)
        print("H" + str(i) + " = " + str(h))