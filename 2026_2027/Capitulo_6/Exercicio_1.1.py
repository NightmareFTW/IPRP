def lista_idades():
    idades = [18, 17, 20, 19, 17, 22]

    print('a) mostrar o número de idades registadas\n' + 
          'b) exibir todas as idades da lista\n' + 
          'c) exibir todas as idades pela ordem inversa\n' + 
          'd) exibir todas as idades excepto a primeira e a última\n' + 
          'e) mostrar a idade menor e a maior\n' + 
          'f) calcular a soma dos valores da lista, sem usar sum\n' + 
          'g) contar quantos elementos são menores do que um valor dado como referência\n' + 'h) verificar se existe algum aluno com 17 anos\n')
    
    menu = input("Seleccione a opção pretendida: ")

    if(menu == 'a'):
        print(len(idades))
    if(menu == 'b'):
        print(idades)
    if(menu == 'c'):
        print(idades[::-1])
    if(menu == 'd'):
        print(idades[1:-1])
    if(menu == 'e'):
        print(min(idades), max(idades))

    if(menu == 'f'):
        soma = 0
        for idade in idades:
            soma += idade
        print(soma)

    if(menu == 'g'):
        referencia = int(input("Digite o valor de referência: "))
        count = 0
        for idade in idades:
            if idade < referencia:
                count += 1
        print(count)
    if(menu == 'h'):
        print(17 in idades)


lista_idades()