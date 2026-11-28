##apply for driving license


age=input("enter your age:> ")
if int(age) >=18 and int(age) <=55:
    print("you are eligible for a driving license")
    application=input("do you want to apply for a driving license (yes/no):> ")
    if application=="yes":
        print("you can apply for a driving license")
    else:
        print("you cannot apply for a driving license")
else:
    print("you are not eligible for a driving license because your age is less then 18") 