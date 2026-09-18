def f(x):
    return x**3 - x - 1

a, b = 1.0, 2.0

for i in range(20):
    m = (a + b) / 2
    if f(a) * f(m) < 0:
        b = m
    else:
        a = m

print("Raiz aproximada:", (a + b) / 2)
