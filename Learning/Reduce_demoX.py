from functools import reduce
Addition = lambda A,B: A+B

Increment = lambda No: No+1

CheckEven = lambda No : (No %2 ==0)

def main():
    Data = [1,2,3,4,5,6]
    print("Input Data : ",Data)

    FData = list(filter(CheckEven,Data))
    print("Data after Filter : ",FData)

    MData = list(map(Increment,FData))
    print("Data after Map : ",MData)

    RData = reduce(Addition,MData)
    print("Data after Reduce : ",RData)


if __name__ == "__main__":
    main()