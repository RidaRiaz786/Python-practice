class Programmer():
    def __init__(self):
        print("the constructor of programmer")
    company = "Mcirosoft"
    name = "default name"
    def show(self):
        print(f"the name of prgrammer is {self.name} and the compnay is {self.company}")

class Coder():
     language = "python"
     def __init__(self):
        print("the constructor of coder")
    
     def printlanguage(self):
        print(f"out of all languages here is your language {self.language}")

class Employee(Programmer , Coder):   #multiple inheritance
    company = "ITC"
    def __init__(self):
        super().__init__()   #also calls parent class constructor but which is writtten first in case of multiple and first the parent class is called and than child
        print("the constructor of employeee")
    def showlanguage(self):
        print(f"the language is {self.language} and the company is {self.company}")

a = Programmer()  #simply runs this class conctrctor
b = Employee()#simply runs this classs constructor

#2
class Demo():
    a = 1
    @classmethod  #decorator
    def showit(cls):   #if we write self it will give object attibut which is 45 so to get class attribut we use class method and cls
        print(f"the class attribute of a is {cls.a}")
    @property  #@name.getter
    def name(self):
        return f"{self.fname} and {self.lname}"
    @name.setter
    def name(self , value):
        self.fname = value.split(" ")[0]
        self.lname = value.split(" ")[1]

d = Demo()
d.a = 45
d.name = "Harry Khan"
print(d.fname)
print(d.lname)
d.showit()

#3
class number():
    def __init__(self,n):
        self.n = n
    def __add__(self , num ):  #self representing after operator number which is 2
        return self.n + num.n


n = number(1)
m = number(2)
print(n + m)