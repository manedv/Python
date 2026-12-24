def Addition(no1,no2):
    result = 0
    result = no1+no2
    return result

def Substraction(no1,no2):
    result = 0
    result = no1-no2
    return result

def main():
    Value1 = int(input("Enter no1 : "))
    Value2 = int(input("Enter no2 :  "))

    ans = Addition(Value1,Value2)
    print("Addition is : ",ans)

    ans = Substraction(Value1,Value2)
    print("Substraction is : ",ans)

if __name__== "__main__":
    main()
    