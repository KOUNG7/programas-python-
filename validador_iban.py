

def validar_iban():
    while True: 
        iban = input() 
        iban = iban.replace(" ","").upper() 
        if not iban.isalnum(): 
            print("apenas digitos e caracteres são aceitos")
            continue  
        elif len(iban) < 15: 
            print("IBAN é pequeno demais")
            continue  
        elif len(iban) > 34: 
            print("IBAN é grande demais")
            continue 
        iban = iban[4:] + iban[0:4].upper()
        iban2 =""
        for i in iban: 
            if i.isdigit(): 
                iban2 += i
            else: 
                i = str((ord(i)-55))
                iban2+= i 
        iban2 = int(iban2) 
        if iban2%97 == 1: 
            print("número valido")
            break 
        else:
            print("número ínvalido")
            continue 
validar_iban()