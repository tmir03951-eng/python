a="mir"
b="mir"
print(a is b)
print(id(a))
print(id(b))



##example 2
a=[10]
b=[10]
print(a is b)
print(id(a))
print(id(b))



##tuple function
a=(10,20,30)
print(type(a))

##example 2
b=10,22,45
print(type(b))

##example 3
c=(10,22.3,True,"hello")
print(type(c))

##convert it into list
tuple1=(35,67,12,34,90)
tuple2=list(tuple1)
tuple2[2]=1111
print(tuple2)
print(tuple(tuple2))



##string
text="mir"
print(tuple(text))
print("".join(text))


##name
