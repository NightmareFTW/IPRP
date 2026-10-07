# 1.
# Escolher sempre a maior moeda possivel e repetir com o troco restante.
# Para cada moeda, indica quantas moedas sao necessarias e % indica o troco que falta.

# 2.
troco = 435

moedas_2_euros = troco // 200
troco = troco % 200

moedas_1_euro = troco // 100
troco = troco % 100

moedas_50_centimos = troco // 50
troco = troco % 50

moedas_20_centimos = troco // 20
troco = troco % 20

moedas_10_centimos = troco // 10
troco = troco % 10

moedas_5_centimos = troco // 5
troco = troco % 5

moedas_2_centimos = troco // 2
troco = troco % 2

moedas_1_centimo = troco // 1
troco = troco % 1

print("2 euros:", moedas_2_euros)
print("1 euro:", moedas_1_euro)
print("50 centimos:", moedas_50_centimos)
print("20 centimos:", moedas_20_centimos)
print("10 centimos:", moedas_10_centimos)
print("5 centimos:", moedas_5_centimos)
print("2 centimos:", moedas_2_centimos)
print("1 centimo:", moedas_1_centimo)

# 3.
# Usar centimos permite trabalhar com numeros inteiros e evita erros de arredondamento.

# 4.
# Com moedas de 1, 7 e 10 centimos e troco de 15 centimos:
# A estrategia escolhe 10 + 1 + 1 + 1 + 1 + 1: 6 moedas.
# A melhor solucao e 7 + 7 + 1: 3 moedas.
