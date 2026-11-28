bill=int(input("total amount is:"))
person=int(input("total person is:"))
share=bill/person
condition=share==245 and share>200
print(f"""
     total amount of bill is {bill}
     total number of person is {person}
     each person share is {share}
     is share equal to 245 and greater than 200 {condition} """)