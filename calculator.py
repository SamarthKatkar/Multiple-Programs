while 1:
    a=float(input("Enter any number: "))
    b=float(input("Enter any number: "))
    print("What operation you want to do:")
    print("1:Sum 2:Sub 3:Multi 4:Div ")
    c=int(input("Enter choice: "))
    match c:
        case 1:
            print(a+b)
        
        case 2:
            print(a-b)
        
        case 3:
            print(a*b)
       
        case 4:
            print(a/b)
        
        case _:
            print("Enter valid input")