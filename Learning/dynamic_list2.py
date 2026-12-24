def Summation(Values):
    print("Values from Summation functions",Values)


def main():  
    Data = []
    Size = int(input("Enter number of elements you want : "))
    print("please enter the elemnets : ")
    for i in range(Size):
        No = int(input())
        Data.append(No)

    Summation(Data)

if __name__ == "__main__":
    main()