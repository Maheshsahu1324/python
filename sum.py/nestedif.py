age = int(input("Enter your age:"))
if age >= 18:
    print("you are eligible for vote")
    if age <= 18:
       print("you are minor")
    else:
       print("you are major")
else:
   print("you are not eligible for vote")