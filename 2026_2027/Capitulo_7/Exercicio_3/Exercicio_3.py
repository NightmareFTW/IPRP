import datetime

def primeiro():
    f_ent = open("2026_2027\\Capitulo_7\\Exercicio_3\\primeiro.txt", "a")
    f_ent.write(str(datetime.datetime.now()) + "\n")
    f_ent.close()

primeiro()