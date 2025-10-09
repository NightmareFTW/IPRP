texto = input("Digite um texto: ")

def codificar(texto):
    resultado = ""
    for char in texto:
        if char.isalpha():
            novo_char = chr(ord(char) - 2)
            resultado += novo_char
        else:
            resultado += char
    print(resultado)

codificar(texto)