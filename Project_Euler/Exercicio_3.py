number = 600851475143
n = 2

while n * n <= number:
    if number % n == 0:
        number = number // n
    else:
        n += 1

print(number)