# rupees=int(input("total rupees:"))
# spend=int(input("total spend:"))
# remining=rupees-spend
# condition=remining>500 and remining<700
# print(f"""
#     total number of rupees is {rupees}
#     total spend is {spend}
#     remining ammount is {remining}
#     is total remining is greater then 500 and less then 700 {condition}""")



##problem 2
# length=int(input("length of rectangle is:"))
# width=int(input("width of rectangle is:"))
# area=length*width
# perimeter=2*(length+width)
# condition=area>30 or perimeter==26
# print(f"""
#    the length of rectangle is {length}
#    the width of rectangle is {width}
#    total area of rectangle is {area}
#    total perimeter of rectangle is {perimeter}
#    is the total area greater then 30 or perimeter is equal to 26 {condition}""")




# ##problem 3
biscuits=int(input("total number of biscuit packets is:"))
groups=int(input("total groups is:"))
total=biscuits//groups
reminder=biscuits%groups
condition=total==5 and reminder==2
print(f"""
    total number of biscuit packets is {biscuits}
    total number of groups is {groups}
    the total after fill all groups is {total}
    the reminder after all groups is full {reminder}
    is total is equal to 5 and reminder is equal to 2 {condition}""")
