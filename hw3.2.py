earn=int(input("earn per day:"))
days=int(input("total noumber of days:"))
total=earn*days
condition=total>2500 and total<3500
print(f"""
     total earning per day is {earn}
     total number of days is {days}
     total earning is {total}
     is total is greater then 2500 and less then 3500 :> {condition}""")
