def Area(Radias,PI):
    result = PI * Radias* Radias
    return result

def main():
    Ans = Area (10.5,3.14)
    print(Ans)

    Ans = Area (PI=3.14,Radias=10.5) # keyword arg
    print(Ans)

if __name__ == "__main__":
    main()