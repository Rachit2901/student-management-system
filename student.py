l1=[]
class Students:
    def __init__(self,name,roll_no,branch):
        self.name=name
        self.branch=branch
        self.roll_no=roll_no
    def show_details(self):
        
           
            print(f"name={self.name}")
            print(f"roll_no={self.roll_no}")
            print(f"branch={self.branch}")
    def add_students(self):
        l1.append(self)
        print("student added succesfully")
    
    
    


x=None
while x!=3:
    
    print("WELCOME")
    print("enter choice")    
    print("1. Add students")
    print("2. View students")
    print("3.exit")
    x=int(input("enter choice"))
    print(f"{x} is what u typed")
    if(x==1):
        name=str(input("name"))
        roll_no=int(input("enter roll_no"))
        branch=str(input("enter branch"))
        stud1=Students(name,roll_no,branch)  
        stud1.add_students()
        
    
    if(x==2):
            print("OPTION 2 REACHED")
            print("Number of students:", len(l1))

            # if len(l1)==0:
            #     print("NO STUDENT FOUND")
            # else:
            #     for c in l1:
            #         c.show_details()
    if(x==3):
        print("programme exited")    