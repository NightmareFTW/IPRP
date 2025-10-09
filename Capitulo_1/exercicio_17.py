import math

def polares(x,y):
    r =math.sqrt(x**2 + y**2)
    teta = math.atan2(y,x)
    return r, math.degrees(teta)

print(polares(1,1))