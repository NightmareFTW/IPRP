def obter_info(nome_ficheiro):
    resultado = {}

    with open(nome_ficheiro, 'r') as f:
        for linha in f:
            linha = linha.strip() 
            if not linha:
                continue

            satelite, dados = linha.split(":", 1)
            atributos = dados.split(",") 

            info = {}
            for item in atributos:
                if item.strip():  
                    partes = item.strip().split(" ", 1)
                    if len(partes) == 2:
                        chave = partes[0] + " "
                        valor = partes[1]
                        info[chave] = valor

            resultado[satelite] = info

    return resultado