

print(">>>>>>>>>>>>>>>>>>> THE LIST OF MOBILE PHONES >>>>>>>>>>>>>>>>>>")
mobiles=["samsung s24","iphone 14","redmi c11"]
print(mobiles)
##seperate dictonary
dictonary={
    "fist mobile phone":{"brand name":"SAMSUNG","storage":"512GB","price":"90000 inr"},
    "second mobile phone":{"brand name":"APPLE","stroage":"512GB","price":"100000 inr"},
    "third mobile phone":{"brand name":"REDMI","stroage":"128GB","price":"15000 inr"}
}
str1="the detail of mobile phone:>>"
print(str1,dictonary["second mobile phone"])
print(dictonary.get("fist mobile phone")["brand name"])






##home work 2
print(">/>/>/>/> WELCOME TO SCHOOL >/>/>/>/>")
name_of_students=["aatif","tawseef","sufyan"]
print(name_of_students)
##seperate dictonary
students_dictonary={
    "fist student":{"name":"aatif","rolll number":22,"attendance":"70%"},
    "second student":{"name":"tawseef","roll number":2,"attendence":"75%"},
    "third student":{"name":"sufyan","roll number":12,"attendence":"95%"}
}
str2="name and student attendence status:>>"
print(str2,students_dictonary["third student"])
print(students_dictonary.get("second student")["attendence"])
