print("😊=======welcome to abc hotel========😊")
##name of gusts
guest_names=["tawseef","ali","ahmad","imroz"]

##seperate dictionary 
guest1={
    "name":"tawseef",
    "room number":121,
    "room type":"double",
    "phone number":1234567890,
    "days of stay":3
}
guest2={
    "name":"ali",
    "room number":122,
    "room type":"single",
    "phone number":1234567891,
    "days of stay":2
}
guest3={
    "name":"ahmad",
    "room number":123,
    "room type":"double",
    "phone number":1234567211,
    "days of stay":5
}
guest4={
    "name":"imroz",
    "room number":124,
    "room type":"single",
    "phone number":123456678,
    "days of stay":7
}
##complete list of guest names
str1="guest names are:::"
print(str1,guest_names)


##room number of a one gust
str2="room number of a guest:::"
str3="phone number of a guest:::"
str4="room type is:::"
print(str2,guest2["room number"])
print(str3,guest2["phone number"])
print(str3,guest2["room type"])
print(guest2["name"])
##booked by another guest
str5="number of days:::"
print(str5,guest4.get("days of stay"))




