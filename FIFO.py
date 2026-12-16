
class QueueError(Exception): 
    pass

class Queue(): 
    def __init__(self): 
        self.__fila = []
    def put(self,val): 
        self.__fila.insert(0,val)
    def get(self): 
            if len(self.__fila) > 0: 
                val = self.__fila[-1] 
                del self.__fila[-1]
                return val 
            else: 
                raise QueueError

obj = Queue()

obj.put(30)
obj.put(40)
print(obj.get())
print(obj.get())