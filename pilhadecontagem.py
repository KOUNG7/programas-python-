class Stack:
    def __init__(self):
        self.__stk = []

    def push(self, val):
        self.__stk.append(val)

    def pop(self):
        val = self.__stk[-1]
        del self.__stk[-1]
        return val

class GetPop(Stack): 
    def __init__(self): 
        Stack.__init__(self)
        self.__contadorop = 0 
    def pop(self): 
        val = Stack.pop(self)
        self.__contadorop +=1 
        return val
    def get_counter(self): 
        return self.__contadorop