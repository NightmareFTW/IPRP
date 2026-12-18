a = 0
b = 0
c = 0
total = 0

for a in range(1, 1000):
    for b in range(1, 1000):
        for c in range(1, 1000):
            if (a + b + c) == 1000:
                if(a ** 2 + b ** 2) == c ** 2:
                    print(a * b * c)
            


