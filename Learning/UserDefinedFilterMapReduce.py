def Addition(A,B):
    return A+B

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

def reduceX(Task,Elements):# Elements = [3,5,7,9]
    Ret = 0
    for No in Elements:
        Ret = Task(Ret,No)

    return Ret #24


def main():
    Data = [1,2,3,4,5,6,7,8,9]

    print("Input data : ",Data)

    FData = list(filterX(CheckEven,Data))
    print("Data After filterx : ",FData) #2,4,6,8

    MData = list(mapX(Increments,FData))
    print("Data After MapX : ",MData) #3,5,7,9

    RData = reduceX(Addition,MData)
    print("Data After reduceX : ",RData)#


if __name__ =="__main__":
    main()