side1=int(input("enter fist side:"))
side2=int(input("enter second side:"))
side3=int(input("enter third side:"))
perimeter=side1+side2+side3
condition=perimeter>20 or perimeter==24
print(f""" 
   fist side of tringle is {side1}
   second side of tringle is {side2}
   third side of tringle is {side3}
   perimeter of tringle is {perimeter}
   is perimeter is greater then 20 or equal to 24 {condition}""")


