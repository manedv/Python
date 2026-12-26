
def filterX(Task,Elements):
    Result = []
    for No in Elements:
        Ret = Task(No)
        if (Ret == True):
            Result.append(No)
    return Result

def mapX(Task,Elements):
    Result=[]

    for No in Elements:
        Result.append( Task(No))

    return Result

def reduceX(Task,Elements):# Elements = [3,5,7,9]
    Ret = 0
    for No in Elements:
        Ret = Task(Ret,No)

    return Ret #24