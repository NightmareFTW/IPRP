def cria_ficheiro(nome_fich, mensagem):
    conteudo = open(nome_fich, 'w')
    conteudo.write(mensagem)
    conteudo.close()

cria_ficheiro('primeiro.txt','ola bom dia\n')