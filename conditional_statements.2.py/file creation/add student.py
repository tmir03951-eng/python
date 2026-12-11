# file=open('students.txt','x')
# file.write('''student1=adnan,
#         student2=ilhlaq,
#         student3=athar,
#         student4=tawseef''')

# file.close()

with open('my_info','x') as tawseef:
    tawseef.write(""" name=tawseef,
adress=kupwara,
class=grudn""")
    
    tawseef.close()