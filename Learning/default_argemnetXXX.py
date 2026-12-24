def Area(Radias=10.5,PI = 3.14): #both defalt arg
    result = PI * Radias* Radias
    return result

def main():
    Ans = Area()
    print(Ans)

    Ans = Area (20.5) # keyword arg
    print(Ans)

    Ans = Area(20.5,7.5) 
    print(Ans)



if __name__ == "__main__":
    main()