def compara_ficheiros():
    with open ("2026_2027\\Capitulo_7\\Exercicio_28\\ficheiro_1.txt", "r", encoding="utf-8") as f:
        with open ("2026_2027\\Capitulo_7\\Exercicio_28\\ficheiro_2.txt", "r", encoding="utf-8") as g:
            linha_num = 1
            while True:
                linha_f = f.readline()
                linha_g = g.readline()

                # Ficheiros exactamente iguais
                if not linha_f and not linha_g:
                    print("Os ficheiros são iguais.")
                    break

                # Caso contrário, mostra o primeiro elemento diferente de cada ficheiro e termina
                if linha_f != linha_g:
                    print(f"Diferença na linha {linha_num}:")
                    print(f"Ficheiro 1: {linha_f.strip()}")
                    print(f"Ficheiro 2: {linha_g.strip()}")
                    break
                linha_num += 1


compara_ficheiros()