temperatura_inicial = float(input("Temperatura inicial (Celsius): "))
temperatura_final = float(input("Temperatura final (Celsius): "))
quantidade_agua = float(input("Quantidade de água (Quilogramas): "))

E = quantidade_agua * (temperatura_final - temperatura_inicial) * 4184

print ("Para a massa de água %.2f, temperatura inicial %.2f e temperatura final %.2f a energia necessária é: %.2f Joules." % (quantidade_agua, temperatura_inicial, temperatura_final, E))