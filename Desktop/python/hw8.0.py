# l1=[10,1,21,4,55,88]
# l1.extend([90,23,76])
# print(l1)

# ##second example
# l2=[23,55,44,65,76]
# l2.append(22)
# l2.append("pie")
# print(l2)


# ##example of insert
# l3=[10,1,21,4,55,88,90,"aadil",True]
# l3.insert(7,"shahid")        
# print(l3)


# ##second example of insert
# l4=[10,1,21,4,55,88,90,"aadil",True]
# l4.insert(-3,"rahul")        
# print(l4)


##remove sub list from the list and add the elements of the sub list to the main list
a1=[1,2,3,[4,5,6]]
a2=a1[0:3]
a3=a1[3]
print(a2+a3)


##new problem
l1=[1,2,3,[4,5,6,[7,8,9]]]
a1=l1[0:3]
a2=l1[3][0:3]
a3=l1[3][3][0:3]
print(a1+a2+a3)



