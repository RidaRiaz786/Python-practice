marks = int(input("enter your marks: "))

if(marks >= 90 and marks <= 100):
    print("your grade is Ex")   # grade = "Ex"
elif(marks >=80 and marks <= 90):
    print("Your grade is A")     #grade = "A"
elif(marks >=70 and marks <= 80):
    print("your grade is B")      #grade = "B"
elif(marks >= 60 and marks <= 70):
    print("your grade is C")     #grade = "C"
elif(marks >= 50 and marks <= 60):
    print("your grade is D")     #grade = "D"
elif(marks < 50):
    print("your grade is F")
    
    #print("your grade is: ", grade)