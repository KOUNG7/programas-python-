import os 
def find(path, dir ):
    try: 
        pasta = os.listdir(path)
    except FileNotFoundError: 
        print("file doesn't exist")
        return 
    for i in pasta: 
        caminho = os.path.join(path, i)
        if os.path.isdir(caminho):
            if i == dir: 
                print(os.path.abspath(caminho))
            find(caminho, dir) 
            

find("./tree","python")


    
