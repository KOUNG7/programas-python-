import calendar 

class  MyCalendar(calendar.Calendar): 
    def count_weekday_in_year(self, ano , dia): 
        soma = 0 
        if dia <0 or dia >6: 
            return None 
        for i in range(1,13): 
            for x in self.monthdays2calendar(ano,i): 
                for z in x: 
                    if dia == z[1] and z[0] !=0: 
                        soma +=1 
        return soma

d = MyCalendar() 

print(d.count_weekday_in_year(2019,0))
