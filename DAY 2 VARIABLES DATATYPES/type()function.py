a = 3.12
print(type(a)) #this will print the type of variable a which is float because it has a decimal point in it
b = "3.12"
print(type(b)) #this will print the type of variable b which is string because it is enclosed in quotes

c = int(a) #this will convert the float value of a to an integer value by removing the decimal part and storing it in variable c
print(type(c)) #this will print the type of variable c which is integer
print(c) #this will print the value of variable c which is 3 because the decimal part has been removed

d = str(a) #this will convert the float value of a to a string value by enclosing it in quotes and storing it in variable d
print(type(d)) #this will print the type of variable d which is string
print(d) #this will print the value of variable d which is "3.12" because it has been converted to a string and enclosed in quotes