##.............using second method..................

##fist method>>>>>>>>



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



###second method>>>>>>>>



students={
    "student1":{
        "name":"aatif",
        "roll number":22,
        "attendence":"75%"
    },
    "student2":{
        "name":"tawseef",
        "roll number":2,
        "attendence":"68%"
    },
    "student3":{
        "name":"sufyan",
        "roll number":12,
        "attendence":"95%"
    }
}
print(students["student2"]["attendence"])





    

