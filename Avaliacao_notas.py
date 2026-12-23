from os import strerror
class StudentsDataException(Exception):
    pass
class StudentError(StudentsDataException): 
    def __init__(self):
        super().__init__("cada linha não pode conter mais de 3 elementos")

class FileEmpty(StudentsDataException):
         def __init__(self):
            super().__init__("Arquivo vazio")


alunos = { }

arquivo = input("digite o nome do arquivo")
try: 
    notas = open(arquivo,"rt")
    linhas = notas.readline().split()
    if len(linhas) == 0:
        raise FileEmpty 
    while linhas != []: 
          
        if len(linhas) != 3: 
            raise StudentError
        nome = linhas[0]+ " " +linhas[1]
        if nome in alunos: 
            alunos[linhas[0]+ " " +linhas[1]] += float(linhas[2])
            linhas = notas.readline().split()
        else: 
            alunos[linhas[0]+ " " +linhas[1]] = float(linhas[2])
            linhas = notas.readline().split()

    for i,n in sorted(alunos.items(), key=lambda item: item[0]):
        print(f"{i} {n}")
    notas.close()
except IOError as e:
    print("erro",strerror(e.errno))

except StudentsDataException as e:
    print("Erro:", e)

except ValueError as e:
    print("O valor da nota não é um float")



