#import threading

def SumEven(No):
    Sum = 0
    for i in range (2,No,2):
        Sum = Sum+i
    #return Sum
    print("Sum of even elements : ",Sum)

def SumOdd(No):
    Sum = 0
    for i in range (1,No,2):
        Sum = Sum+i
    #return Sum
    print("Sum of Odd elements : ",Sum)

def main():
    SumEven(900000000)
    SumOdd(900000000)
    

if __name__ == "__main__":
    main()