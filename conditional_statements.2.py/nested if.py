email=input("enter correct email:> ")
if email=="admin112@gmail.com":
    password=input("enter correct password:> ")
    if password=="admin112":
        print("login successful")
    else:
        print("password is incorrect")
else:
    print("email is incorrect")
    
    
    
    
    
    
##example of double verification
email=input("enter correct email:> ")
if email=="mir123@gmail.com":
    password=input("enter correct password:> ")
    if password=="mir123":
        verification=input("enter verification code:> ")
        if verification=="22345":
           print("verification code is correct")
        else:
             print("verification code is incorrect")
    else:
        print("password is incorrect")
else:
    print("email is incorrect")

        
