lim = 2_000_000

total = 0
final = 0

for i in range(2, lim):
    primo = True
    
    for j in range(2, lim):
        if(i % j) == 0:
            primo = False
    if primo:
        total += 1
            
            
print(total)