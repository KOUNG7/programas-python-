class WeekDayError(Exception): 
    pass 


class Weeker(): 
    def __init__(self,dia): 
        self.__dias = ["Mon","Tue","Wed","Thu","Fri","Sat","Sun"]
        self.__dia = dia 
        if self.__dia not in self.__dias: 
            raise WeekDayError
        else: 
            self.__diaatual = self.__dias.index(self.__dia) 

    def __str__(self): 
        return self.__dia

    
    def add_days(self, n): 
        self.__diaatual =(self.__diaatual + n) % 7
        self.__dia = self.__dias[self.__diaatual]


    def subtract_days(self, n): 
        self.__diaatual =(self.__diaatual - n) % 7 
        self.__dia = self.__dias[self.__diaatual]
        
        