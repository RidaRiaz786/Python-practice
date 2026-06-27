a = int(input("enter a number: "))
b = int(input("enter another number: "))# now both numbers are stored as integers and we can perform mathematical operations on them like addition, subtraction, multiplication, etc.
print(a)
print(b)
print("The sum of a and b is ",a+b) #this will work because a and b are integers and we can add two integers together to get the sum of two numbers

c = input("enter a number: ")
d = input("enter another number: ") #now both c and d are stored as strings
print("The sum of c and d is ",c+d) #this will not work because c and d are strings and we cannot add two strings together to get the sum of two numbers, instead it will concatenate the two strings together to get a new string which is the combination of both strings
print("The sum of c and d is ",int(c)+int(d))# this will work because we are converting the string input to integer using int() function before adding them together to get the sum of two numbers