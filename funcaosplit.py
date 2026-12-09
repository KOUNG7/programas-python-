string = input("")
def mysplit(string) :
    lista = []
    servo =""
    for i in range(len(string)):
        if string[i].isspace() == False:
            servo += string[i]
            if i == (len(string)-1): 
                lista.append(servo)
                servo =""
        else:
            if servo !="":
                lista.append(servo)
                servo =""
            
    return lista 

print(mysplit(string))



        




          
 


