import Arithematic as Ar
# Ar si alise for moduel
def main():
    Value1 = int(input("Enter no1 : "))
    Value2 = int(input("Enter no2 :  "))

    ans = Ar.Addition(Value1,Value2)
    print("Addition is : ",ans)

    ans = Ar.Substraction(Value1,Value2)
    print("Substraction is : ",ans)

if __name__== "__main__":
    main()
    