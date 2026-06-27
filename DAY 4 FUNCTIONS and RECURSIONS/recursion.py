'''
factorial(0) = 1
factorial(1) = 1
factorial(2) = 2 x 1
factoiral(3) = 3 x 2 x 1
factoiral(4) = 4 x 3 x 2 x 1
factoiral(5) = 5 x 4 x 3 x 2 x 1

factorial(n) = n x (n-1) x......3 x 2 x 1
factorial(n) = n * factorial(n-1)
'''
def factorial(n):
    if( n == 1 or n == 0):
        return 1
    return n * factorial(n-1)

n = int (input("enter a number: "))
print(f"the factoiral of n is {factorial()}")