import math
import matplotlib.pyplot as plt

#Cálculo do número harmónico
def num_harmonico(n):
    if n == 1:
        return 1
    else:
        return 1/n + num_harmonico(n - 1)
    
limite = int(input("Limite de n? "))

print(num_harmonico(limite))

#Gráfico
plt.plot(range(1, limite + 1), [num_harmonico(i) for i in range(1, limite + 1)])

plt.xlabel('n')
plt.ylabel('Número Harmónico H(n)')
plt.title('Gráfico do Número Harmónico')

plt.show()