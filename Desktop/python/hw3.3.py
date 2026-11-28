# math=int(input("marks in mathematic subject is:"))
# english=int(input("marks in english subject is :"))
# condition=math>70 and english>80
# print(f"""
#      total marks in math subject {math}
#      total marks in english subject{english}
#      is total marks of math is greater then 70 and english greater then 80 {condition}""")



  


##problem 2
# pens=int(input("total number of pens is:"))
# cost=int(input("cost of per pen is:"))
# total=pens*cost
# condition=total<70 or total==60
# print(f"""
#      total number of pens is {pens}
#      price per pen is {cost}
#      total price is {total}
#      is total price is less then 70 or total price is equal to 60 {condition}""")






##problem 3
chocolates=int(input("total number of chocolates is:"))
packed=int(input("total number of packets is:"))
groups=chocolates//packed
reminder=chocolates%packed
condition=groups==5 and reminder==4
print(f"""
    the total number of chocolates is {chocolates}
    total number of packets is {packed}
    total number of groups formed is {groups}
    after share in groups reminder is {reminder}
    is the groups is equal to 5 and reminder is equal to 4 {condition}""")
