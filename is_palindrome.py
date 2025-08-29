

racer ="Racar"
tbc=racer.lower()
result=True
for i in range(len(tbc)):
    if tbc[i]==tbc[(len(tbc)-1)-i]:
        result=True
    else:
        result=False
        break
    


print(result)
       
        
    
