cad = 'o rato roeu a rolha'
vogais = 'aeiou'
cad_alt = cad

for v in vogais:
    if v in cad:
        cad_alt = cad_alt.replace(v, ' ')

print(cad_alt)