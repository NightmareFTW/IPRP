def a():
    return "10"

def test():
    x = 0
    for i in range(len([1, 2, 3, 4, 5])):
        if i % 2 == 0:
            x = x + i
            print(x)
        if i > 3:
            print(x)
        x += a()

test()