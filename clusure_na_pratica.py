def criar_desconto(percentual): 
    def preco(valor): 
        i = valor *(1 - percentual/100)
        return i
    return preco 

cenario_1 = criar_desconto(10)
cenario_2 = criar_desconto(25)

print(cenario_1(200) , cenario_2(200))

