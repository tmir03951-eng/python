##create mini banking system using python
print("======welcom to my bank=======")
register_name=" "
register_email=" "
register_password=" "
register_mpin=" "

while True:
    
    print("1.sign up:> ")
    print("2.sign in :> ")
    print("3.exit:> ")
    
    choice=input("enter ypur choice :> ")
    
    if choice == "1":                                                         ##sign up
        print("PLEASE SIGN UP ....")
        print("=== create your account===")
        
        name=input("enter your name:> ")
        email=input("enter your email:> ")
        password=input("enter ypur password:> ")
        conform_password=input("enter your password again:> ")
        mpin=input("enter your mpin:> ")
        conform_mpin=input("enter your mpin again:> ")
        
        
        if name=="":
            print("name can not b empty...")
            
        elif "@" not in email:
            print("invallid email adress")
            
        elif len(password)<7:
            print("password must contain atleast 7 digit")
            
        elif password != conform_password:
            print("password does not match please try again")
            
        elif len(mpin) != 4 or not mpin.isdigit():
            print("mpin must contain 4 digits")
            
        elif mpin!=conform_mpin:
            print("mpin does not match")
            
        else:
            register_name=name
            register_email=email
            register_password=password
            register_mpin=mpin
            
            print("account create sucessfully 😎")
            
    
    elif choice == "2":                                                          ##sign in
        
        if register_email==" ":
            print("please create account fist ...")
            
        else:
            email=input("enter your email:> ")
            
            if email==register_email:
                password=input("enter your password:> ")
                if password==register_password:
                    mpin=input("enter your mpin:> ")
                    if mpin==register_mpin:
                        print("WELCOME TO MY BANK")
                        name=input("enter your email")
                        if name==register_name:
                            print("user name verified")
                            print("login sucessfully....🙃")
                            
                        else:
                            print("incorrect user name")
                    else:
                        print("incorrect mpin")
                else:
                    print("incorrect password")
            else:
                print("email is not register")
                
    elif choice=="3":                                                                 ##exit
        print("======THANK YOU======")
        
        break
    else:
        print("invallid choice please try again")                