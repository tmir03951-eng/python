##second example

mobilebrands=["SAMSUNG","APPLE","REDMI"]
str1="the mobile brands in our shops are:>>"
print(str1,mobilebrands)

##seperate dictonary
mobile_brands={
    "mobile phone 1":{
        "brand name":"SAMSUNG",
        "stroage":"512GB",
        "price":"90000 inr"
                      },
    "mobile phone 2":{
        "brand name":"APPLE",
        "stroage":"512GB",
        "price":"100000 inr"
    },
    "mobile phone 3":{
        "brand name":"REDMI",
        "stroage":"128GB",
        "price":"15000 inr"
    }
}

print(mobile_brands["mobile phone 1"]["stroage"])
print(mobile_brands["mobile phone 3"])





##second example >>>>>


list_of_players=["kohli","kamran","camron"]
print(list_of_players)

##seperate dictonary
players={
    "player one":{
        "name":"kohli",
        "age":"36 years",
        "team":"INDIA",
        "runs":90
    },
    "player two":{
        "name":"kamran",
        "age":"27 years",
        "team":"PAKISTAN",
        "runs":55
    },
    "players three":{
        "name":"camron",
        "age":"29 years",
        "team":"AUSTRALIA",
        "runs":80
    }
    
}
print(players["player one"])
print(players["player two"]["team"])





##third example>>>>
name_of_employees=["zain","kartik","ikhlaq"]
print(name_of_employees)

##seperate list of employees
employees={
    "employee 1":{
        "name":"zain",
        "employee id":2234543,
        "salary":"25000 inr"
    },
    "employee 2":{
        "name":"kartik",
        "employee id":223443,
        "salary":"20000 inr"
    },
    "employee 3":{
        "name":"ikhlaq",
        "employee id":2234233,
        "salary":"22000 inr"
    }
}

print(employees["employee 2"]["salary"])
print(employees["employee 1"])