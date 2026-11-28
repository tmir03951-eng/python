# l1={12,55,444,33,55,66}
# for i in l1:
#     print(i)
    
    
    
    
# ##extract the even numbers from the list
# l2=[40,33,72,98,13,7,56]
# for i in l2:
#     if i%2==0:
#         print("even number are" ,i)
        
        
        
        
        
# ##example 
# name=["imroz","asif","adnan","wamiq","tawseef","ikhlaq","madiya"]
# for i in name:
#     if i in ["wamiq","tawseef","madiya"]:
#         print(i)
        
        
# ##example 
# name=["imroz","asif","adnan","wamiq","tawseef","ikhlaq","madiya"]
# for i in name:
#     if i.startswith("a") or i.startswith("i"):
#         pass
#     else:
#         print(i)
        
        
        
        
        
##example
studentinfo={
    "name":"tawseef",
    "age":23,
    "adress":"kupwara",
    "corse":"ds"
}
for i,j in studentinfo.items():
    print(i,j)
    print(j,i)