def Display(*No): #varibale argument type function
    print(type(No))
    print(No)
    print(len(No))

def main():
    Display(11,22,"Pune",12.34,True)

if __name__=="__main__":
    main()
