'''
*** TESTE ***
'''

# 2. 
'''
def misterio(A):
    m = len(A)
    R = []
    for i in range(len(A[0])):
        r = []
        for j in range(m):
            r.append(A[m-j-1][i])
        R.append(r)
    return R

print(misterio(((1, 2, 3), (4, 5, 6))))
print(misterio(('a', 'bc', 'def', 'ghij')))
print(misterio([[10, 11, 12, 13]]))
print(misterio(misterio(([[3, 6], [1, 5], [0, 2]]))))

'''

# 3.
'''
Desenvolva uma função 'conta_ocorrencias' que, dadas duas strings, conte o numero de vezes que a segunda string ou a sua inversao podem ser encontradas 
na primeira. Tenha em conta que pode haver sobreposiçao entre as diferentes ocorrencias. Caso a inversao da segunda string seja igual a propria string, 
cada ocorrencia deve ser contada apenas uma vez. Não e permitido usar quaisquer metodos de strings como 'count', 'startswith, 'etc'

'''
def conta_ocorrencias(s, sub):
    inverso = sub[::-1]
    contar = 0
    i = 0
    while i <= len(s) - len(sub):
        if s[i:i+len(sub)] == sub or (inverso != sub and s[i:i+len(sub)] == inverso):
            contar += 1
        i += 1
    return contar

# Exemplos: 

print(conta_ocorrencias('aaaaa', 'aaa'))
print(conta_ocorrencias('bcababaxxbc', 'ab'))
print(conta_ocorrencias('caccbcbcabb', 'cbc'))


# 4. 