Lista = [20, 18, 17, 19, 30, 32]

# Ponto 1 - Mostre o número de idades

#print(len(Lista))

# Ponto 2 - Exiba todas as idades da lista

#print(Lista)

# Ponto 3 - Exiba todas as idades na ordem inversa à da lista fornecida

#list.reverse(Lista)
#print(Lista)

# Ponto 4 - Exiba todas as idades excepto a primeira e a última da lista

#print(Lista[1:len(Lista)-1])

# Ponto 5 - Mostre a idade menor e a maior

#print(max(Lista))
#print(min(Lista))

# Ponto 6 - Calcule e mostre a soma dos valores na lista

#print(sum(Lista))

# Ponto 7 - Calcule e mostre o número de elementos de valor abaixo de um outro, dado como referência

#referencia = 20
#contador = 0

#for idade in Lista:
#    if idade < referencia:
#        contador += 1
#print(contador)

# Ponto 8 Verifique se existe algum aluno com 17 anos

if 17 in Lista:
    print ("True")
else:
    print ("False")