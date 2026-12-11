def leitura_segura(prompt, min_val, max_val):
    while True:
        try:
            
            valor = int(input(prompt))
            
           
            if valor < min_val or valor > max_val:
                print(f"Erro: o valor não está dentro do intervalo permitido ({min_val}..{max_val})")
            else:
              
                return valor
                
        except ValueError:
           
            print("Erro: valor inválido")

minimo = int(input("Digite o limite mínimo: "))
maximo = int(input("Digite o limite máximo: "))

numero_valido = leitura_segura(f"Digite um número entre {minimo} e {maximo}: ", minimo, maximo)
print("O número é:", numero_valido)


