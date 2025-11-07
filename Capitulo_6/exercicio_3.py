L1 = [1,2,3]
L2 = ['a','b','c']

def alterna(L1, L2):
    nova = []
    for i in range(len(L1)):
        nova = nova + {[L1[i]] + [L2[i]]}
    return nova

print(alterna(L1, L2))