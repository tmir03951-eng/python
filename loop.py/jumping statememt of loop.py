# # ##break loop  (1)

# # for i in range(0,10):
# #     print(i)
# #     if i==5:
# #         break
    
# # ##using while to break
# # i=0
# # while i<10:
# #     print(i)
# #     if i==5:
# #         break
# #     i+=1
    
    
    
    
# ##continue loop   (2)

# for i in range(1,10):
#     if i==5:
#         continue
#     print(i)            ##it skip the number inside i==5  (5)
    
    
    
# ##example
# l1=["ikhlaq","wamiq","adil","adnan","imroz"]
# for i in l1:
#     if i=="adil":
#         continue
#     print(i)
    
    
    
    
##pass loop   (3)
l1=["ikhlaq","wamiq","adil","adnan","imroz"]
for i in l1:
    if i.startswith("a"):
        pass
    else:
        print(i)
        
        
        
# ##
# l1=[99,84,56,66]
# i=0
# while i<len(l1):
#     print(l1[i])
#     i+=1
    
    
##reverse order
l1=[99,84,56,66]
i=len(l1)-1
while i>-1:
    print(l1[i])
    i-=1
    
    
    
    
    
    
    
    
    
    
    
    
    
    
    
    
    
    
    
##d1={
#     "name":"adnan",
#     "age":20,
#     "phone number":234567,
#     "city":"srinagar"
# }

# keys=list(d1.keys())
# i=0
# while i<len(keys):
#     key=keys[i]
#     print(key,d1[key])
#     i+=1