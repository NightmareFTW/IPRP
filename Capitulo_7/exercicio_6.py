file_name = input("Digite o nome do ficheiro: ")

# Função para copiar o conteúdo do ficheiro
def copy_file(file_name):
    f_ent = open(file_name, 'r')
    copia = f_ent.read()
    #print(copia)
    f_ent.close()
    return copia

# Guardar cópia do ficheiro na variável x
x = copy_file(file_name)

def cria_ficheiro(x):
    conteudo = open("copia.txt", 'w')
    conteudo.write(x)
    conteudo.close()

#Criar o ficheiro novo
cria_ficheiro(x)