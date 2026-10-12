# Enunciado
i = 100
total = 0
while i > 0:
    if i % 7 == 0:
        total = total + i
    i = i - 3
print (total)

# Trocar while por for

i = 100
total = 0

for i in range(100, 0, -3):
    if i % 7 == 0:
        total = total + i
print(total)