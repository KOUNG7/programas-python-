class Pilha: 
    def __init__(self):
        self.__pilha_lista = [] 

    def push(self,val): 
        self.__pilha_lista.append(val)

    def pop(self): 
        val = self.__pilha_lista[-1]
        del self.__pilha_lista[-1]
        return val 

objeto_pilha = Pilha()

objeto_pilha.push(3)
print(objeto_pilha.pop())  



