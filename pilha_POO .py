class Pilha: 
    def __init__(self):
        self.__pilha_lista = [] 

    def push(self,val): 
        self.__pilha_lista.append(val)

    def pop(self): 
        val = self.__pilha_lista[-1]
        del self.__pilha_lista[-1]
        return val 

class AdicionandoPilha(Pilha):
    def __init__(self): 
        Pilha.__init__(self)
        self.__sum = 0 
    def push(self, val): 
        self.__sum+=val 
        Pilha.push(self, val)
    def pop(self): 
        val = Pilha.pop(self)
        self.__sum -= val 
        return val 
    def getsum(self): 
        return self.__sum



