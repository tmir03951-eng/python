
file=open('student.txt','x')
file.write("welcom to my new file")
file.close()                                      ##creats a new file...bottom




rf=open('student.txt','r')
print(rf.read())

##append

file2=open('student.txt','a')
file2.write('hellow world')
file2.close()