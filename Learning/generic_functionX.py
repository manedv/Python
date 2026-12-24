def Addition(no1,no2):
    result = None
    result = no1+no2
    return result

def main():
    ans = Addition(10,11)
    print("Addition A is : ",ans)

    ans = Addition(10,11.5)
    print("Addition B is : ",ans)

    ans = Addition("Jay","Ganesh")
    print("Addition C is : ",ans)

if __name__ == "__main__" :
    main()