conta_menores = (5,[2, 8, 6, 5, 3, 2])

def menores_que_n(n, lista):
    count = 0
    for item in lista:
        if item < n:
            count += 1
    return count

print(menores_que_n(*conta_menores))