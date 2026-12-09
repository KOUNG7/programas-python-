def acharpalavra(): 
    
    while True: 
        indice = 0
        contador = []    
        firstword = input("").upper()
        secondword = input("").upper() 
        if not firstword.isalpha() or not secondword.isalpha(): 
            print("digite apenas letras")
            continue
        secondword = list(secondword) 
        for i in range(len(firstword)): 
            for x in range(len(secondword)): 
                if firstword[i] == secondword[x]:  
                    if x < indice: 
                        continue                       
                    else: 
                        contador.append(x)
                        indice = x
                        secondword[x] = "*"
                        break
        if len(contador) != len(firstword):
            print("palavra não encontrada")
            break
        elif contador == sorted(contador): 
            print("palavra encontrada")
            break
        else: 
            print("palavra não encontrada")
            break
   
acharpalavra()