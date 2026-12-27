# Serial processing with singal thread
def Add(A,B):
    Ans = A+B
    print("Addition is : ",Ans)

def Sub(A,B):
    Ans = A-B
    print("Substraction is : ",Ans)

def main():
    print("Main Thread  started")

    Add(10,11)
    Sub(11,10)

    print("Main Thread Terminated")


if __name__ == "__main__":
    main()