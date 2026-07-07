class Employee:
    language = "Py"   #class attributes
    salary = 1200000   #class attribute
    def __init__(self , name , salary , language):    #dunder method which is automatically calls
        print("I am creating an object")
        self.name = name
        self.salary = salary
        self.language = language

    def getinfo(self):  #without accepting self argument it causes error 
        print(f"language is {self.language} and salary is {self.salary}")
    @staticmethod  #is used when function doesnt need to accept self argument
    def greet():
        print("good morning")

harry = Employee("Harry" , 1300000 , "js") #pass to the init function which should also accepting these arguments
harry.name = "Harry"  #instance attribute
harry.language = "js"
print(harry.name , harry.language , harry.salary ) #prints js or language beacuse instance attribut get preference
harry.getinfo()     #it is like employee.getinfo(harry) thats why the function accept self argument
harry.greet()

