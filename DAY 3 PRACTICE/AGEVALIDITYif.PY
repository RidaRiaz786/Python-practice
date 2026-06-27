a = int(input("Enter your age: "))

if (a >= 18):
    print("You are eligible to vote")
elif(a == 0):
    print("You are entering 0")
elif(a < 0):
    print("Invalid age")
else:
    print("You are not eligible to vote")

print("end of program")