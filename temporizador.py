class Timer(): 
    def __init__(self,horas = 0,minutos = 0,segundos = 0):
        self.__horas = horas 
        self.__minutos = minutos 
        self.__segundos = segundos 

    def __str__(self): 
        if self.__horas < 10:
            horas ="0" + str(self.__horas)
        else: horas = str(self.__horas)
        if self.__minutos < 10:
                minutos ="0" + str(self.__minutos)
        else: minutos = str(self.__minutos)
        if self.__segundos < 10:
                segundos ="0" + str(self.__segundos)
        else: segundos = str(self.__segundos)

        return f"{horas}:{minutos}:{segundos}"

    def next_second(self): 
        self.__segundos += 1 
        if self.__segundos == 60: 
            self.__minutos += 1 
            self.__segundos = 0 
        if self.__minutos == 60:
            self.__horas += 1 
            self.__minutos = 0 
        if self.__horas == 24:
             self.__horas = 0 
    
    def previous_second(self):
        self.__segundos -= 1 
        if self.__segundos == -1: 
            self.__minutos -= 1 
            self.__segundos = 59 
        if self.__minutos == -1:
            self.__horas -= 1 
            self.__minutos = 59 
        if self.__horas == -1:
            self.__horas = 23
        


obj = Timer(23,59,59)
print(obj)
obj.next_second()
print(obj)




    
    







