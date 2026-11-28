a={10,22}
print(type(a))

##example
set1={22,13,45,22,44,13}
print(set1)               ##double value will not be printed


##example 2
set2={"tawseef","mir","ali","tawseef"}
print(set2)               ##double value will not be printed


###example 3
set1={22,13,45,22,44,13}
print(sorted(set1))               



##addition of set
a={12,43,55}
a.add(232)
print(a)

##add of two set
a={12,43,54,66}
b={33,88,99}
a.update(b)
print(a)

##add with list
a={12,34,54}
b=[11,22,33]
a.update(b)
print(a)


##add with tuple
a={12,44,56}
b=(12,)
a.update(b)
print(a)

##remove method
set_of_name={"aadil","intasaar","mir"}
set_of_name.remove("aadil")
print(set_of_name)


##clear the set
a={12,34,54,55}
a.clear()
print(a)

##union method
a={1,2,3,4}
b={3,4,5,6}
c=a.union(b)
d=a|b               ##both c and d are union
print(c)
print(d)


##example 2
a={12,13,14}
b={1,2,3}
c={12,2,15,33}
d=a|b|c
print(d)


##intersection
set1={12,33,24,44}
set2={12,66,44,32}
c=set1.intersection(set2)
d=set1&set2
print(c)
print(d)


##difference method
a={12,32,22,11}
b={78,22,44,11}
c=a.difference(b)
print(c)


