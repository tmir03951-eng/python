##upper case
a="i am learning"
b=a.upper()
print(b)


##lower case
str1="LETTER"
str2=str1.lower()
print(str2)


##title case
a2="python is computer lenguage"
b2=a2.title()
print(b2)


##strings supliting method
sentence="i am learning python and we have complete half sylabus"
splits=sentence.split()
print(splits)

##example
sentence2="i am learning python,we have completed half syllbus"
splits=sentence2.split(",")
print(splits)


##example 2
sentence3="i am learning python and we have completed half syllbus"
splits=sentence3.split("and")
print(splits)
print(len(sentence3))
print(max(sentence3))
print(min(sentence3))
print("or ".join(splits))



##strip method
name="     tawseef     "
print(name)
print(name.strip())


##second example
name="###tawseef###"
print(name.strip("#"))

##replace method
text="i like java"
a=text.replace("java","python")
print(a)


##example
num="91849395460"
a=num.replace("91","")
print(a)