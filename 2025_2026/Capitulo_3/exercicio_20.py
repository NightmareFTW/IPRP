texto = input("Digite um texto: ")

def codificar(texto):
    resultado = ""
    for char in texto:
        if char.isalpha():
            novo_char = chr(ord(char) + 2)
            resultado += novo_char
            if novo_char > 'z' and char.islower():
                resultado = resultado[:-1] + chr(ord(novo_char) - 26)
        else:
            resultado += char
    print(resultado)

codificar(texto)

'''
texto = input("Digite um texto codificado: ")

def decodificar(texto):
    resultado = ""
    for char in texto:
        if char.isalpha():
            if char.islower():
                novo_char = chr((ord(char) - ord('a') - 2) % 26 + ord('a'))
            else:
                novo_char = chr((ord(char) - ord('A') - 2) % 26 + ord('A'))
            resultado += novo_char
        else:
            resultado += char
    print(resultado)

decodificar(texto)

'''