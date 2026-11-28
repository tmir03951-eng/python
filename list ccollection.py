# list1=["tawseef",1.8,20,"ils acadamy",True]
# print(list1)


##empty list
# list1=[ ]
# list2=[70,22,44,56,76]
# print(list2[3])     ##positive index
# print(list2[-2])    ##negative index



##list hobbies
list1=["cricket","video game","foot ball","riding"]
print(list1[3])           ##positive index
print(list1[-2])



##positive index
list1=["tawseef",22,34,"roll number","anything"]
print(list1[1:4])               ##in this 1 includes but 4 can not include

            

##example
list5=[70,88,90,54,55,69,65]
print(list5[0:2]+list5[3:5]+list5[6:])




##new problem
list1=[90,23,54,69,55,76,88]
print(list1[0:6:2])          ##2 step aaga chal ta hai

#how to create an empty list
list1=[10,20,23,45,67,89,99]
print(list1[0:7:3])       



##2
list2=[70,88,90,34,56]
print(list2[-5:-3])


##reverse the list
list1=[70,88,90,34,56]
print(list1[5: :-1])         ##-1 indicates we have to go one by one (-1,-2,-3,-4) if there is -2 then (-1,-3,-5)


##problem
list2=[70,88,90,34,56]
print(list2[:-4:-1])





##list methods
list1=[False,True,70,23,45,65,76,88,97]     ##false represents 0 and true represents 1
##length of the list
print(len(list1))

##maximum number in the list
print(max(list1))

##minimum number in the list
print(min(list1))

##sort the list in ascending order
list1.sort()
print(list1)

##sort the list in descending order
list1.sort(reverse=True)
print(list1)

##sum of the list
print(sum(list1))

##append the list
#example
list1=[12,43,56,22]
list1.append(90)
list1.append(100)       ##append method add elements one by one at the end of the list
print(list1)            ##append method add the element at the end of the list



##extend method
list1=[12,43,56,22]
list1.append([90,1,11])
print(list1)


##insert method
list1=[12,43,56,22]
list1.insert(2,90)     ##insert method add the element at the specified index
print(list1)


##pop method
list1=[12,43,56,22]
list1.pop(-2)     ##pop method removes the  element from the list
print(list1)
