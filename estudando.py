from os import strerror
contadores = {chr(ch): 0 for ch in range(ord('a'), ord('z') + 1)}

nome_arquivo = input("qual o nome do arquivo de entrada?")
soma = 0 


try: 
    arquivo = open(nome_arquivo, "rt")
    letra = arquivo.read(1).lower()
    while letra != '': 
        if letra in contadores: 
            soma = contadores.get(letra) + 1 
            contadores[letra] = soma
        letra = arquivo.read(1).lower()       
    arquivo.close()
except IOError as e:
    print("erro",strerror(e.errno))

for i,n in contadores.items(): 
    if n > 0:
        print(f"{i} -> {n}") 


