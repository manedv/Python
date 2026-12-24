def Area(PI = 3.14,Radias): # generated error 
    result = PI * Radias* Radias
    return result

def main():
    Ans = Area (10.5,3.14)  #Sequence 
    print(Ans)

    Ans = Area (PI=3.14,Radias=10.5) # keyword arg
    print(Ans)

    Ans = Area(10.5) #Default arguamnet
    print(Ans)

    Ans = Area(10.5,7.5) #Default arguamnet not active here
    print(Ans)



if __name__ == "__main__":
    main()