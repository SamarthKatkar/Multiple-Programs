num=input("Enter your pan number:")
pan=num.upper()
if pan[0:5].isalpha() and pan[5:9].isdigit() and pan[-1].isalpha() and len(pan)==10:
    print("Valid pan number: ",pan)
else:
    print("Invalid pan number")
 