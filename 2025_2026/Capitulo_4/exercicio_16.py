velocidade_descolagem = float(input("Velocidade de descolagem (m/s): "))
aceleracao_descolagem = float(input("Aceleração para descolagem (m/s²): "))

c = velocidade_descolagem**2 / (2 * aceleracao_descolagem)

print("Para a velocidade %.2f e aceleração %.2f o comprimento mínimo da pista é: %.2f." % (velocidade_descolagem, aceleracao_descolagem, c))