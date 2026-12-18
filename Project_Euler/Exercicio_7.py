num = 13
count = 0

for i in range(1, num + 1):
    if num % i == 0 and num < count:
        count += 1
        continue
    else:
        print(num)