def Display(Name, Marks, Age):
    print(" Students Name : ",Name)
    print(" Students Markes : ",Marks)
    print(" Students Age : ",Age)

def main():
    #Display("Rahul",78.90,34) // positional arg
    #Display(34,"Rahul",78.90)
    Display(Age=34,Name="Rahul",Marks=78.90)  #Keyword arg
    #Display(Name = "Pooja",Age = 36,90.89)  ->Not allowd becouse Marks not added in call
if __name__ == "__main__":
    main()
    