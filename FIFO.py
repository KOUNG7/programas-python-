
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

class SuperQueue(Queue):
    def __init__(self): 
        Queue.__init__(self)    
        self.__contador = 0       
         
    def put(self,val): 
        self.__contador+=1
        Queue.put(self,val) 

    def get(self): 
        val = Queue.get(self)    
        self.__contador-=1 
        return val 

    def isempty(self): 
        if self.__contador == 0: 
            return True 
        else: return False
    
        


obj = SuperQueue() 
obj.put(10)
print(obj.isempty()) 