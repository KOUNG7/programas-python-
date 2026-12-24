from os import strerror

class SalesDataException(Exception): 
    pass 
class FileEmpty(SalesDataException): 
    def __init__(self):
        super().__init__("Não é possível ler um arquivo vazio") 

    
class InvalidLine(SalesDataException): 
   def __init__(self):
           super().__init__("Linha Inválida") 


vendas = {}
total = 0 
arquivo = input("digite o nome do arquivo")
linhas = None
try: 
    linhas = open(arquivo,"rt")
    produto = linhas.readline().split()

    if produto == []:
        raise FileEmpty  
    while produto != []:
        if len(produto) != 3 or int(produto[1]) < 1 or float(produto[2]) <= 0: 
            raise InvalidLine
        
        verificar = produto[0]

        if verificar in vendas: 
            vendas[verificar] += int(produto[1]) * float(produto[2])
            
        else:
            vendas[verificar] = int(produto[1]) * float(produto[2])
            
        produto = linhas.readline().split()
            

    linhas.close()

    linhas = open(arquivo +".rel","wt")
    for i,n in sorted(vendas.items(),key=lambda item:item[1], reverse = True): 
        total +=n
        linhas.write(f"{i} -> R$ {n:.2f}\n")
    linhas.write(f"TOTAL -> R$ {total:.2f}")
    linhas.close()

except SalesDataException as e: 
     print("Error:",e)
except ValueError as e: 
    print("Error:",e)
except IOError as e:
    print("erro",strerror(e.errno))
finally: 
    if linhas is not None:
        linhas.close()  
    

"""Para testar a funcionalidade deste código eu recomendo baixar o arquivo *vendas.txt* para ter um arquivo seguindo os requisitos, fique a vontade para modificar o quanto quiser"""


    

    