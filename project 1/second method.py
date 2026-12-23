print("========WELCOME TO MY BANK=========")

email=input("enter your email :> ")

while True:
    pin=input("set a four digit pin :> ")
    
    if pin.isdigit() and len(pin)==4:
        break
    else:
        print("invalid pin pin must b four digits.....")
        
attempts=4

while attempts>0:
    entered_pin=input("enter your pin:> ")
    
    if entered_pin==pin:
        print("login sucessfully....")
        break
    else:
        attempts-=1
        if attempts > 0:
            print(f"incorrect pin attempts left only : {attempts}")
        else:
            print("account locked too many attempts....")
            exit()
 

mpin=input("create your 4 digit mpin:>")
if len(mpin)==4 and mpin.isdigit():
    print("MPIN creates sucessfully....")
else:
    print("MPIN must b 4 digits")           
            
balance=0
history=[]

while True:
    print("======banking system======")

    print("1. deposit")
    print("2. withdraw")
    print("3. show balance")
    print("4. reset pin")
    print("5. exit")


    choice=input("chose an option...")

    if choice== "1":                                       ##deposit the money...
        amount=int(input("enter amount :> "))
    
        if amount>0:
            balance+=amount
            print(f"{amount} deposited sucessfully....")
            print(f"new balance : {balance}")
        
        else:
             print("amount must be greater then zero......")
        
        

    elif choice=="2":                                       ##withdraw amount....  
        amount=int(input('enter your amount :> '))
        
        if amount < balance:
            balance-= amount
            print(f"{amount} amount withdraw sucessfully...")
            print(f"new balance : {balance}")
            
        else:
            print("invalid amount...")
        
    
    elif choice== "3":
        print("====account detail====")
        
        print("account holder:",email)
        print("balance :: ", balance)
        
    elif choice=="4":
        print("===reset pin===")
        
        old_pin=input("enter your pin :>")
        
        if old_pin==mpin:
            new_pin=input("enter your new pin...")
            confirm_pin=input("confirm your pin...")
            
            if len(new_pin)==4 and new_pin.isdigit():
                
            
                if new_pin==confirm_pin:
                    mpin=new_pin
                    print("pin reset sucessfully...")
                else:
                    print("pin does not match...")
            else:
                print("pin must b 4 digits...")
        else:
            print("incorrect old pin...")
            
    elif choice=="5":
        print("have a good day 🤑")    
        
    else:
        print("invallid option choice please select valid option")         