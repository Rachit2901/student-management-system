room=[]
class car:
    def __init__(self,brand,year):
        self.brand=brand
        self.year=year
    def add_car(self):
      room.append(self)
    def show_car(self):
        if len(room)==0:
            print("no car available")
        else:
        
            for el in room:
            
                print(f"brand:{el.brand}")
                print(f"year={el.year}\n")

        

print("WELCOME")
print("enter choice")    
print("1. Add Car")
print("2. View Cars")

print("3. Exit")
x=None
while x!=3:
    x=int(input("enter choice"))
    if(x==1):
        brand=str(input("enter brand"))
        year=int(input("enter year"))
        c=car(brand,year)       
        c.add_car()
    if(x==2):
        c1=car(0,0)
        c1.show_car()
    if(x==3):
        print("programme exited")
    




    
        