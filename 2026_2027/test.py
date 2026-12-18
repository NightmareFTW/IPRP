'''
*** TESTE ***
teste_tp3_tp8
'''

# 2. (30 pontos)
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

# 3. (30 pontos)
'''
Desenvolva uma função 'conta_ocorrencias' que, dadas duas strings, conte o numero de vezes que a segunda string ou a sua inversao podem ser encontradas 
na primeira. Tenha em conta que pode haver sobreposiçao entre as diferentes ocorrencias. Caso a inversao da segunda string seja igual a propria string, 
cada ocorrencia deve ser contada apenas uma vez. Não e permitido usar quaisquer metodos de strings como 'count', 'startswith, 'etc'

'''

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

'''

# 4. 30 pontos

'''
Uma partição de um conjunto e um conjunto de subconjuntos disjuntos cuja reunião e o conjunto original. Por exemplo, o conjunto 'S = {0, ...., n-1}'
como uma lista de sublistas de elementos de $S$ tal que:

- Para todos os valores 'i' e 'j' em cada sublista, 'L[i] == L[j]';
- Para todos os valores 'i' e 'j' em sublistas diferentes, 'L[i] != L[j]';
- Os elementos de 'S' em cada sublista estão ordenados por ordem crescente;
- As sublistas estão ordenadas entre si por ordem crescente dos seus primeiros elementos.

Exemplo:
print(particao([7, 3, -1, 3, -1, 4]))
print(particao([8, 7, 8, 7, 10, 6, 10, 7, 9, 10]))

Resultado
[[0], [1, 3], [2, 4], [5]]
[[0, 2], [1, 3, 7], [4, 5, 6, 8, 9]]

'''

'''
def particao(L):
    D = {}
    for i in range(len(L)):
        D.setdefault(L[i], []).append(i)
    return list(D.values())

# -Alternativa-

def particao(L):
    D = {}
    for i in range(len(L)):
        D.setdefault(L[i], []).append(i)
    return list(D.values())


# Exemplos:
print(particao([7, 3, -1, 3, -1, 4]))
print(particao([8, 7, 8, 7, 10, 6, 10, 7, 9, 10]))

'''


# 5. 

'''
A funcao primos(n) enumera os primos 'n' numeros primos. Escolha em cada espaço a opção que faz a funcao funcionar correctamente.
'''
'''
def primos(n):
    P = list()
    k = 2
    while len(P) < n:
        primo = True
        for x in P:
            if not (k % x):
                primo = False
                break
        if primo:
            P.append(k)
        k += 1
    return P

print(primos(10))
'''

'''
number = int(input("\n"))

if number > 0 and number % 2 == 0:
    print("positivo e par\n")
elif number > 0 and number % 2 != 0:
    print("positivo e impar\n")
elif number < 0:
    print("negativo\n")
elif number == 0:
    print("nulo")
    
'''
import turtle
t = turtle.Turtle()

t.penup()
t.goto(-100,50)
t.pendown()
t.setheading(20)
t.forward(200)
t.right(120)
t.forward(100)
t.right(140)
t.forward(200)


turtle.done()