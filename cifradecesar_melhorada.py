def cifradecesar():
    texto = input("digite o texto\n") 
    while True: 
        cod = ""
        intervalo =input("o intervalo deve ser um número inteiro entre 1 e 25\n")
        try: 
            intervalo = int(intervalo)
        except: 
            print("o intervalo tem que ser um número inteiro")
            continue
        if intervalo < 1 or intervalo > 25: 
            print("O intervalo deve estar entre 1 e 25")
            continue 
        for i in texto: 
            if i.isalpha(): 
                if ord(i) >= 97 and ord(i) <=122: 
                    if (ord(i) + intervalo) > 122: 
                        i = chr(ord(i) + intervalo - 26)
                        cod+=i
 
                    else: 
                        i = chr(ord(i) + intervalo)
                        cod += i   
                else: 
                    if (ord(i) + intervalo) > 90: 
                        i = chr(ord(i) + intervalo - 26)
                        cod+=i
                     
                    else: 
                        i = chr(ord(i) + intervalo)
                        cod += i  
            else: 
                cod += i   
        break                          
    return cod 

print(cifradecesar())