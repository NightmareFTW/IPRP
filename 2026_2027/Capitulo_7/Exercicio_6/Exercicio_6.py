def numeros():
    f_ent = open("2026_2027\\Capitulo_7\\Exercicio_6\\numeros.txt", "a")
    for i in range(1, 101):
        f_ent.write(str(i) + "\n")
    f_ent.close()

numeros()

def ler_calcular():
    f_ent = open("2026_2027\\Capitulo_7\\Exercicio_6\\numeros.txt", "r")
    numeros = f_ent.readlines()
    f_ent.close()
    numeros = [int(n.strip()) for n in numeros]
    return sum(numeros)

print(ler_calcular())