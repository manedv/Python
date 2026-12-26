
def filterX(Task,Elements):
    Result = []
    for No in Elements:
        Ret = Task(No)
        if (Ret == True):
            Result.append(No)
    return Result

def CheckEven(No):
    return (No % 2 ==0)

def main():
    Data = [1,2,3,4,5,6]

    print("Input data : ",Data)

    FData = list(filterX(CheckEven,Data))
    print("Data After filterx : ",FData)


if __name__ =="__main__":
    main()