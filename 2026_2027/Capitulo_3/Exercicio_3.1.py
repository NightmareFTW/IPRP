import math


# Solução 1
a = "Test_A"
b = "Test_B"

dummy = a
a = b
b = dummy

print (a)
print (b)

# Solução 2

a, b = a, b

print (a)
print (b)

