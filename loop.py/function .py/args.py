def Totalmarks(*args):
    print(type(args))
    print(args)
Totalmarks(78,43,55,78,90)



##sum of marks
def Totalmarks(*args):
    sum=0
    for i in args:
        sum+=i
    print(sum)
Totalmarks(78,43,55,78,90)



