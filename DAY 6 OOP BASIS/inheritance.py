#single inheritance

class Train():
    trainno = 345
    def getinfo(self):
        print(f"the train number is {self.trainno}")

class arrival(Train): #single inheritance
    fro = "karachi"
    to = "Lahore"
    def showinfo(self):
       print(F"the trai with number {self.trainno} is moving from {self.fro} to {self.to}")

a = arrival()
a.getinfo()
a.showinfo()

#2 multiple inheritance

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

b.show()
b.printlanguage()
b.showlanguage()

#3 multilevel inheritance

class Worker():
    a = 1
    def __init__(self):
        print("the constructor of worker")

class Manager(Worker):
    b = 2
    def __init__(self):
        super().__init__()
        print("the constructor of manager")

class Head(Manager):
    c = 3
    def __init__(self):
        super().__init__()   #also calls parent class constructor
        print("the constructor of head")

W = Worker()
#print(W.b)   #cant do because we are trying to access child class through parent
print(W.a)
M = Manager() #through it we can access both above classes function and attributes
print(M.a)
print(M.b)
h = Head()
print(h.a)
print(h.b)
print(h.c)