l1=[]
class Student:
    def __init__(self,name,roll_no,branch):
        self.name=name
        self.branch=branch
        self.roll_no=roll_no
    def add_student(self):
        
        l1.append(self)

        
       


while True:
    x=None  
    print("WELCOME")
    print("enter choice")    
    print("1. Add students")
    print("2. View students")
    print("3.search student")
    print("4.remove student")
    print("5.exit")

    x=int(input("enter choice"))
    if(x==1):
        name=str(input("enter name:"))
        roll_no=int(input("enter roll no:"))
        branch=str(input("enter branch:"))
        stud1=Student(name,roll_no,branch)
        stud1.add_student()
    if(x==2):
        for el in l1:
            print(f"name:{el.name}")
            print(f"branch:{el.branch}")
            print(f"roll_no:{el.roll_no}")
    if(x==3):
        i=0
        found=0       
        m=int(input("enter roll no"))       
        while(i<len(l1)):
            if(l1[i].roll_no==m):
                print(f"name :{l1[i].name}")
                print(f"roll no :{l1[i].roll_no}")
                print(f"branch :{l1[i].branch}")
                found+=1
                break
            else:
                i+=1
        if found==0:

             print("not found")
    if(x==5):
        print("programme ended")
        break
    if(x==4):
        s=0
        l=int(input("enter roll no"))
        for el in l1:
            if(el.roll_no==l):
                l1.remove(el)
                
                s+=1
                break
        if(s>0):
            print("student removed sucessfully")
        else:
            print("student not found")




                
                
                


        