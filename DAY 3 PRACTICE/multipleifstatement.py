a = int(input("Enter your age: "))

#if statement no 1
if(a % 2 == 0):
    print("a is an even number")
#end of if statement no 1

#if statement no 2
if (a >= 18):
    print("You are eligible to vote")
elif(a == 0):
    print("You are entering 0")
elif(a < 0):
    print("Invalid age")
else:
    print("You are not eligible to vote")
#end of if statement no 2

print("end of program")