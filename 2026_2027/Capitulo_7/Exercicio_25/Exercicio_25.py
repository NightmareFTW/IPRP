def aplicacao():
    opcao_menu = input("1 - Introduzir novo título\n2 - Marcar uma música como emprestada/devolvida\n3 - Mostrar todas as músicas de um certo tipo\n4 - Mostrar a duração total da colecção (mm:ss)\n\nSeleccione uma opção: ")

    if opcao_menu == "1":
        titulo = input("Introduza o título da música: ")
        with open("2026_2027\\Capitulo_7\\Exercicio_25\\musicas.txt", "a", encoding="utf-8") as f:
            interprete = input("Introduza o intérprete da música: ")
            tipo = input("Introduza o tipo de música: ")
            duracao = input("Introduza a duração em segundos: ")
            emprestada = input("Está emprestada? (sim/nao): ")
            f.write(f"{interprete};{titulo};{tipo};{duracao};{emprestada}\n")

    if opcao_menu == "2":
        titulo = input("Introduza o título da música: ")
        with open("2026_2027\\Capitulo_7\\Exercicio_25\\musicas.txt", "r", encoding="utf-8") as f:
            linhas = f.readlines()
        with open("2026_2027\\Capitulo_7\\Exercicio_25\\musicas.txt", "w", encoding="utf-8") as f:
            for linha in linhas:
                if linha.split(";")[1] == titulo:
                    emprestada = input("Está emprestada? (sim/nao): ")
                    partes = linha.strip().split(";")
                    partes[4] = emprestada
                    linha = ";".join(partes) + "\n"
                f.write(linha)


    if opcao_menu == "3":
        tipo = input("Introduza o tipo de música: ")
        with open("2026_2027\\Capitulo_7\\Exercicio_25\\musicas.txt", "r", encoding="utf-8") as f:
            for linha in f:
                partes = linha.strip().split(";")
                if len(partes) >= 5 and partes[2].strip().casefold() == tipo.strip().casefold():
                    print(f"{partes[0].strip()} - {partes[1].strip()} ({partes[2].strip()}) - {partes[3].strip()} s - emprestada: {partes[4].strip()}")

    if opcao_menu == "4":
        total_segundos = 0
        with open("2026_2027\\Capitulo_7\\Exercicio_25\\musicas.txt", "r", encoding="utf-8") as f:
            for linha in f:
                total_segundos += int(linha.split(";")[3])
        minutos = total_segundos // 60
        segundos = total_segundos % 60
        print(f"Duração total: {minutos:02d}:{segundos:02d}")

aplicacao()