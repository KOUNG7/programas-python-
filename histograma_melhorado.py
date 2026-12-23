from os import strerror
contadores = {chr(ch): 0 for ch in range(ord('a'), ord('z') + 1)}

nome_arquivo = input("qual o nome do arquivo de entrada?")
frequencia =[]

try: 
    arquivo = open(nome_arquivo, "rt")
    letra = arquivo.read(1).lower()
    while letra != '': 
        if letra in contadores: 
            soma = contadores.get(letra) + 1 
            contadores[letra] += 1
        letra = arquivo.read(1).lower()       
    arquivo.close()

    arquivo_saida = open(nome_arquivo+"hist", "wt")
    for i,n in sorted(contadores.items(), key=lambda item: item[1], reverse=True):
        if n > 0:
            arquivo_saida.write(f"{i} -> {n}\n")
    arquivo_saida.close()

except IOError as e:
    print("erro",strerror(e.errno))



        