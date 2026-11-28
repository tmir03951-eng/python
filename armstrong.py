##arm strong number example
num=input("enter a number:> ")
sum=0
i=0
t1=tuple(num)
r=int(t1[0])**len(num)+int(t1[1])**len(num)+int(t1[2])**len(num)
if str(r)==num:
    print('the given num is armstrong..')
else:
    print('not an armstrong number')

