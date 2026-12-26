from Marvelloustools import *

Addition = lambda A,B : A+B

Increments = lambda No : No+1

CheckEven = lambda No: (No % 2 ==0)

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