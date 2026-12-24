def Display(*No): #varibale argument type function
    print(type(No))
    print(No)
    print(len(No))

def main():
    Display()
    Display(11,22,"a")

if __name__=="__main__":
    main()
