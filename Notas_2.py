# sub_items("teste", "e", (4,))
# teeeesteeee

def sub_items(palavra, letra, tuplo):
    nova_palavra = ""
    for char in palavra:
        if char == letra:
            nova_palavra += char * tuplo[0]
        else:
            nova_palavra += char
    print(nova_palavra)

sub_items("teste", "e", (4,))

# sub_items("batata", "ta", (2,3))
# baaattaaattaaa

def sub_items(palavra, sub_palavra, tuplo):
    nova_palavra = ""
    i = 0
    while i < len(palavra):
        if palavra[i:i+len(sub_palavra)] == sub_palavra:
            nova_palavra += sub_palavra * tuplo[0]
            i += len(sub_palavra)
        else:
            nova_palavra += palavra[i]
            i += 1
        print(nova_palavra)


# sub_items("xbpto" "xbo", (2, 0, 4))
# xxptoooo

def sub_items(palavra, sub_palavra, tuplo):
    nova_palavra = ""
    i = 0
    while i < len(palavra):
        if palavra[i:i+len(sub_palavra)] == sub_palavra:
            nova_palavra += sub_palavra * tuplo[0]
            i += len(sub_palavra)
        else:
            nova_palavra += palavra[i]
            i += 1
    print(nova_palavra)