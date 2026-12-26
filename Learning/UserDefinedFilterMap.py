

def Increments(No):
    return No+1

def filterX(Task,Elements):
    Result = []
    for No in Elements:
        Ret = Task(No)
        if (Ret == True):
            Result.append(No)
    return Result

def CheckEven(No):
    return (No % 2 ==0)

def mapX(Task,Elements):
    Result=[]

    for No in Elements:
        Result.append( Task(No))

    return Result


def main():
    Data = [1,2,3,4,5,6]

    print("Input data : ",Data)

    FData = list(filterX(CheckEven,Data))
    print("Data After filterx : ",FData)

    MData = list(mapX(Increments,FData))
    print("Data After MapX : ",MData)


if __name__ =="__main__":
    main()