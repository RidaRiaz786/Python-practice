class Programmer():
    company = "Microsoft"

    def __init__(self , name , salary , pin):
        self.name = name
        self.salary = salary
        self.pin = pin
    def getinfo(self):
        print(f"The name of employee is {self.name} and salary is {self.salary} with pin {self.pin}")

P = Programmer("harry" , 1200000 , 3456)
P.getinfo()
R = Programmer("Rohan" , 1100000, 3457)
R.getinfo()


#2
class Calculator():
    def __init__(self , n):  #we can write other words in place of self
        self.number = n
    
    def getsquare(self):
        print(f"The square of number is {self.number * self.number}")
    def getcube(self):
        print(f"The cube of number is {self.number * self.number *self.number}")
    def getsquareroot(self):
        print(f"The squareroot is {self.number**1/2}")
    @staticmethod
    def greet():
        print("Good Morning")

C = Calculator(4)
C.getsquare()
C.getcube()
C.getsquareroot()
C.greet()


#3
class Demo():
    a = 4

O = Demo()
print(O.a)  #prints class attribute beacuse instance attribute not present
O.a = 0      #instance attribute set
print(O.a)  #prints instance attribute
print(Demo.a)  #prints class attribute


#4
from random import randint
class Train():
    def book(self ,trainno ,fro , to):
        print(f"Ticket is booked in train no {trainno} from {fro} to {to}")
    def getstatus(self , trainno):
        print(f"train no is {trainno} is running successfully")
    def getfare(self , trainno , fro , to):
        print(f"Ticket fare in train no {trainno} from {fro} to {to} is {randint(222,555)}")

T = Train()
T.book(123 , "lahore" , "karachi")
T.getstatus(123)
T.getfare(123 , "Lahore" , "Karachi")
