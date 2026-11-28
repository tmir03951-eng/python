marks=int(input(" enter your marks to get your grade::"))
if marks>100 or marks<0:
    print("you have entered invalid marks please enter valid marks")
elif marks>=90 and marks<=100:
    print("your grade is A1")
elif marks>=80 and marks<90:
    print("your grade is A2")
elif marks>=70 and marks<80:
    print("your grade is B1")
elif marks>=60 and marks<70:
    print("your grade id B2")
else:
    print("mahnat kar mahnat")