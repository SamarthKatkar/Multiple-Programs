while 1:
    pas = int(input("Enter your password:"))
    
    if pas==1234:
        print("Logged in sucessfull")
        break
    elif pas!=1234:
        print("Enter valid password")
        
        password = "Y2k123"
entered_pass = input("Enter Password: ")

while (entered_pass != password):
    entered_pass = input("Wrong Password! Try again and enter Password: ")

print("Success! You are logged in")
