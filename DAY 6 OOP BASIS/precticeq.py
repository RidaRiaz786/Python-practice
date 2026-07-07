class twodvector():
    def __init__(self , i , j):
        self.i = i 
        self.j = j
    def show(self):
        print(f" {self.i}  and  {self.j}")
class threedvector(twodvector):
    def __init__(self , i , j , k):
        super().__init__(i , j)
        self.k = k
    def showit(self):
        print(f" {self.i}  and  {self.j}  and {self.k}")

o = twodvector(1 , 2)
b = threedvector(1 , 2 , 3)
b.show()
b.showit()

#2
class animals():
    pass

class pets(animals):
    pass

class dogs(pets):
    @staticmethod
    def bark():
        print("the dog barks")

d = dogs()
d.bark()

#3
class employee():
    salary = 235
    increment = 20
    @property
    def salaryafterincrement(self ):
        return (self.salary + self.increment)
    @salaryafterincrement.setter
    def salaryafterincrement(self , newsalary):
        self.increment = newsalary - self.salary
    

e = employee()
print(e.salaryafterincrement)
e.salaryafterincrement = 290
print(e.increment)

#4
class complex():
    def __init__(self , r , i):
        self.r = r
        self.i = i
    def __add__(self, c2):
        return complex(self.r +c2.r , self.i +c2.i)
    def __str__(self):  #work as translator for complex number representation
        return f"{self.r} + {self.i}i"   #complex number represnetation 
    def __mul__(self , c2):
        return complex(self.r * c2.r - self.i * c2.i , self.r * c2.i + self.i * c2.r)
    
c1 = complex(1 , 2)
c2 = complex(2 , 3)
print(c1 + c2)
print(c1 * c2)


#5
class vector():
    def __init__(self , vec):
        self.vec = vec
    def __str__(self):
        return f"{self.vec}"
    def __add__(self , v2):
        newvec = []
        for i in range(len(self.vec)):
            newvec.append(self.vec[i] + v2.vec[i])
        return vector(newvec)
    def __mul__(self , v2):
        newvec = []
        for i in range(len(self.vec)):
            newvec.append(self.vec[i] * v2.vec[i])
        return vector(newvec)
    def __len__(self):
        return len(self.vec)
    
v1 = vector([1 , 2 , 3])
v2 = vector([4 , 5 , 6])
print(v1 + v2)
print(v1 * v2)
print(len(v1))

#6
class Vector:
    def __init__(self, i, j, k):
        self.i = i
        self.j = j
        self.k = k

    # Overloading the '+' operator
    def __add__(self, c2):
        return Vector(self.i + c2.i, self.j + c2.j, self.k + c2.k)

    # Overloading the '*' operator (Dot Product)
    def __mul__(self, c2):
        return (self.i * c2.i) + (self.j * c2.j) + (self.k * c2.k)

    def __str__(self):
        return f"{self.i}i + {self.j}j + {self.k}k"
    def __len__(self):
        return 3  # Since it's a 3D vector, the length is always 3


# --- Creating 3 Vector Objects ---
v1 = Vector(1, 2, 3)   # 1i + 2j + 3k
v2 = Vector(4, 5, 6)   # 4i + 5j + 6k
v3 = Vector(7, 8, 9)   # 7i + 8j + 9k
print(v1)
print (f"v1 = {v1}")
print(f"v2 = {v2}")
print(f"v3 = {v3}")
print(f"Length of v1: {len(v1)}")

# Adding all three together
# Python does this step-by-step: (v1 + v2) runs first, then adds v3
total_sum = v1 + v2 + v3
print(f"Total Sum (v1 + v2 + v3): {total_sum}")

