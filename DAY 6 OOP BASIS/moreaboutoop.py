class Student:
    def __init__(self):
        self.name = "Ali"          # Public
        self._course = "Python"    # Protected
        self.__marks = 90          # Private

    def show_marks(self):
        print("Marks:", self.__marks)

s = Student()

# Public
print("Name:", s.name)

# Protected
print("Course:", s._course)

# Private (This will cause an error)
# print(s.__marks)

# Accessing private variable through a method
s.show_marks()

#2
class Book:
    def __init__(self, title):
        self.title = title

class Library:
    def __init__(self):
        self.book = Book("Python Basics")

library = Library()

print(library.book.title)

#4
class Animal:
    def sound(self):
        print("Animal Sound")

class Dog(Animal):
    def sound(self):
        print("Bark")

class Cat(Animal):
    def sound(self):
        print("Meow")

Dog().sound()
Cat().sound()