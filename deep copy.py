##shallow copy

l1=[1,2,3,[4,5,6]]
l2=l1.copy()
l2[3].append(11)
print(l1)           ##if append add in l1 then it is called shallow 


##new example
l1=[1,2,3,[4,5,6]]
l2=l1.copy()
l2.append(99)      ##99 does not add in l1 becz we only add element in nested list then we call it as shallow
print(l1)


##deep copy

import copy
l1=[1,2,3,[4,5,6]]
l2=copy.deepcopy(l1)
l2[3].append(999)
print(l2)
print(l1)              ##deep copy does not change in l1


##example of using tuple

import copy
l1=(1,2,3,[4,5,6])
l2=copy.deepcopy(l1)
l2[3].append(999)
print(l2)
print(l1)
