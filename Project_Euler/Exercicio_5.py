number = 20
result = 0

while True:
    for i in range(1, 21):
        result = number % i
        if result != 0:
            number += 1
            break
    else:
        break

print(number)