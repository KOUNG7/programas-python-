def verificar_palindromo():
    palavra2 = []
    vazia = ""
    palavra = input("digite uma palavra\n").upper().replace(" ","")
    for i in range(len(palavra)):
        if palavra[i].isalpha():
            palavra2.insert(0,palavra[i])
    vazia = vazia.join(palavra2)
    if vazia == palavra: 
        print("É um palíndromo")
        
    else: 
        print("Não é um palíndromo")
        

                
verificar_palindromo()