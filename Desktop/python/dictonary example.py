# ##add more keys in a dictonary



# student_info={
#     1:"imroz",
#     2:"age",
# }
# student_info[3]="mir"
# print(student_info)
# print(student_info.items())


# ##add two dictonary
# name={
#     112:"mir"
# }
# name2={
#     113:"tawseef"
# }
# name.update(name2)
# print(name)



# ##second type
# student={
#     "imroz":{
#         "hobies":["coder","bk","rb"] 
#     },
#     "asif":{
#         "age":24,
#         "hobies":["web","ml"]
#     } 
# }
# print(student["asif"]["hobies"])





##example
all_guests={
  "guest1":{
    "name":"tawseef",
    "room number":121,
    "room type":"double",
    "phone number":1234567890,
    "days of stay":3
           },
  "guest2":{
    "name":"ali",
    "room number":122,
    "room type":"single",
    "phone number":1234567891,
    "days of stay":2
            },
  "guest3":{
    "name":"ahmad",
    "room number":123,
    "room type":"double",
    "phone number":1234567211,
    "days of stay":5
           }
  }

print(all_guests["guest2"]["room number"])