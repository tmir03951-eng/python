# class totalsalary:
#     def __init__(self,name,dept,sal,bonus):
#         self.name=name
#         self.dept=dept
#         self.sal=int(sal)
#         self.bonus=int(bonus)
        
#     def cal_total_salary(self):
#         print(f"the total salary is {self.sal+self.bonus}")
#     def detail(self):
#         print(f"name : {self.name}")
#         print(f"dept : {self.dept}")
        
# imroz=totalsalary("mia imroz","CR","30000","5000")
# imroz.cal_total_salary()
# imroz.detail()




        
class student:
    def __init__(self,name,adress,rollno,*marks):
        self.name=name
        self.adress=adress
        self.rollno=rollno
        self.marks=marks
        
    def displayname(self):
        print(f"name of the student is {self.name}")
        
    def displayadress(self):
        print(f"adress : {self.adress}")
        
    def displayrollnumber(self):
        print(f"thew roll number is {self.rollno}")
        
    def cal_total_marks(self):
        print(f"the total marks is {sum(self.marks)}")
    def cal_percentage(self):
        print(f"the percentage is {(sum(self.marks)/500)*100}")
        
        
        
cyan=student("cyan","srinagar","123456",97,55,33,55,90)
cyan.cal_percentage()
cyan.cal_total_marks()





##i have minimise above example
class student:
    def __init__(self,name,adress,rollno,*marks):
        self.name=name
        self.adress=adress
        self.rollno=rollno
        self.marks=marks
        
    def displaydetail(self):
        print(f"name of the student is {self.name}")
        print(f"adress : {self.adress}")
        print(f"the roll number is {self.rollno}")
        
    def cal_total_marks(self):
        print(f"the total marks is {sum(self.marks)}")
    def cal_percentage(self):
        print(f"the percentage is {(sum(self.marks)/500)*100}")
        
        
        
cyan=student("cyan","srinagar","123456",97,55,33,55,90)
cyan.displaydetail()