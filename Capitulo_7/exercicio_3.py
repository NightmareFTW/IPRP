def nova_linha_b(nome_fich, texto):
    conteudo = open(nome_fich, 'a')
    conteudo.write('\n' + texto)
    conteudo.close()

nova_linha_b('primeiro.txt','ola boa tarde\n')