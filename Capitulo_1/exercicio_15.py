import math

quantidade_agua = float(input("Digite a quantidade de água em litros: "))

garrafa_5l = quantidade_agua // 5
garrafa_1_5l = (quantidade_agua % 5) // 1.5
garrafa_0_5l = ((quantidade_agua % 5) % 1.5) // 0.5
garrafa_0_25l = (((quantidade_agua % 5) % 1.5) % 0.5) // 0.25

print(f"Serão necessárias {int(garrafa_5l)} garrafas de 5 litros, {int(garrafa_1_5l)} garrafas de 1.5 litros, {int(garrafa_0_5l)} garrafas de 0.5 litros e {int(garrafa_0_25l)} garrafas de 0.25 litros para armazenar {quantidade_agua} litros de água.")