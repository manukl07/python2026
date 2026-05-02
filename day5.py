class ComputerShop:
    def __init__(self,r,h):
        self.ram=r
        self.hdd=h
    def powerOn(self):
        print("Computer Switched On...")

    def config(self):
        print(f"{self.ram} of Ram and {self.hdd} of HDD")
        
com1=ComputerShop("8 GB","500 GB")
com1.config()

com2=ComputerShop("32 GB","1 TB")
com2.config()



# class Student:
#     pass

# st1=Student()
# st2=Student()
# st3=Student()
# st4=Student()
# st5=Student()
# print(type(st1))
# print(type(st2))


# class Building:
#     # daf staircase()
#     pass

# building1=Building()
# print(type(building1))