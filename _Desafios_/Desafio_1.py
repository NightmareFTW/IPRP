#Jorge Diogo Pessoa Borges - 2025128398

# palíndromo com 5 dígitos

s = input().strip()  # ler texto

# verificar se tem exatamente 5 dígitos e se é igual ao inverso
if len(s) == 5 and s.isdigit() and s == s[::-1]:
    print("True")  # é palíndromo
else:
    print("False")  # não é palíndromo