cad = 'osso'

print(cad[::] in cad[::-1])


cad_2 = 'Anotaram a data da maratona'

cad_2_alt = cad_2.strip()
#print(cad_2_alt)
cad_2_alt = cad_2_alt.replace(' ', '')
#print(cad_2_alt)
cad_2_alt = cad_2_alt.lower()
#print(cad_2_alt)


print(cad_2_alt[::] in cad_2_alt[::-1])