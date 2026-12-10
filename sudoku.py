sudoku = []

def montando_sudoku(): 
    for i in range(9): 
        while True: 
            linha = input("digite a linha")
            if not linha.isdigit(): 
                print("digite apenas números")
                continue
            elif (linha.find("0")) > -1: 
                print("não é possível digitar 0")
                continue
            else: 
                if len(linha) != 9: 
                    print("cada linha deve conter 9 número")
                    continue 
                break
        linha = list(linha)
        sudoku.append(linha)
    return sudoku 

def verificando_sudoku(tabuleiro):
    ponto = 0 
    i=0
    verificacao = ['1','2','3','4','5','6','7','8','9']
    for lista in tabuleiro: 
        if sorted(lista) != verificacao:
            print("sudoku invalido!") 
            break  
        else: ponto += 1
    lista = []
    for x in range(9): 
        for i in range(9): 
            lista.append(tabuleiro[i][x])
        if sorted(lista) != verificacao: 
            print("sudoku invalido!") 
            break
        else: lista = []
    
    ponto += 1
    for i in range(9):
        for linhas in range(3):
            for colunas in range(3): 
                x = tabuleiro[linhas][colunas]
                lista.append(x)
                del tabuleiro[linhas][colunas]
        if sorted(lista) != verificacao:
            print("sudoku invalido!") 
            break  
        else: ponto += 1 
    if ponto == 3: 
        print("sudoku válido")

def main(): 
    montando_sudoku() 
    verificando_sudoku(sudoku)
        

        
                    
