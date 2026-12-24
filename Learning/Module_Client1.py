import Arithematic

def main():
    Value1 = int(input("Enter no1 : "))
    Value2 = int(input("Enter no2 :  "))

    ans = Arithematic.Addition(Value1,Value2)
    print("Addition is : ",ans)

    ans = Arithematic.Substraction(Value1,Value2)
    print("Substraction is : ",ans)

if __name__== "__main__":
    main()
    