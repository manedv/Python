import Marvellous_list
# call user defined module called 
def main():  
    Data = []
    Size = int(input("Enter number of elements you want : "))
    print("please enter the elemnets : ")
    for i in range(Size):
        No = int(input())
        Data.append(No)

    Ans = Marvellous_list.Summation(Data)
    print("Summation is : ",Ans)

if __name__ == "__main__":
    main()