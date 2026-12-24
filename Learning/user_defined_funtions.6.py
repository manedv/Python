def Addition(no1,no2):
    result = 0
    result = no1+no2
    return result

def main():
    Value1 = int(input("Enter no1 : "))
    Value2 = int(input("Enter no2 :  "))

    Sum = Addition(Value1,Value2)

    print("Addition is : ",Sum)

if __name__== "__main__":
    main()
    