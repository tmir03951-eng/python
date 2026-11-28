# recharge=int(input("recharge per month is:"))
# month=int(input("total number of months:"))
# total=recharge*month
# condition=total>900 and total<1100
# print(f"""
#    cost of recharge per month is {recharge}
#    total number of months is {month}
#    total cost is {total}
#    is total recharge is greater then 900 and total recharge is less then 1100 {condition}""")





##problem 2
# cost=int(input("cost of an item is:"))
# discount=int(input("total discount is:"))
# price=cost-discount
# condition=price<700 or price==670
# print(f"""
#    the actual cost of item is {cost}
#    the discount per item is {discount}
#    final price of item is {price}
#    is final price is less then 700 or final price is equal to 670 {condition}""")




##problem 3
bottles=int(input("total number of bottles is :"))
perbox=int(input("bottles packed per box is:"))
boxes=bottles//perbox
reminder=bottles%perbox
condition=boxes==7 or reminder==3
print(f"""
    total number of bottles is {bottles}
    bottles packed per box is {perbox}
    total number of boxes filled is {boxes}
    after filling all boxes reminder is {reminder}
    is number of full boxes equal to 7 or reminder equal to 3 {condition}""")