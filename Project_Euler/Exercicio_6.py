import math

total_root = 0
total_sum = 0
total_sum_final = 0
total = 0

for i in range(1, 101):
    total_root += i ** 2
    total_sum += i
    
total_sum_final = total_sum ** 2

total = total_sum_final - total_root

print(total)
