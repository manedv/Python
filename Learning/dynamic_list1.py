

def main():  
    Data = []
    Size = int(input("Enter number of elements you want : "))
    print("please enter the elemnets : ")
    for i in range(Size):
        No = int(input())
        Data.append(No)

    print("User Enterd data : ",Data)

if __name__ == "__main__":
    main()