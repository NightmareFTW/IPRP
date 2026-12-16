sum_final = 0
a = 1
b = 2

while a < 4000000:
    if a % 2 == 0:
        sum_final += a
    a, b = b, a + b

print(sum_final)
