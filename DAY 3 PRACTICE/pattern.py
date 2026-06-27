n = int(input("enter a number: "))

'''for i in range(1,n+1):           #ans
    print(" "* (n-i), end ="")   #  *
    print("*"* (2*i-1), end ="") # ***
    print("")                    #*****'''

'''for i in range(1,n+1):   # ans *
    print("*"* i)                #**
                                 #***'''

for i in range(1,n+1):
    if(i==1 or i==n):
        print("*" * n )
    else:
       print("*",end="")         #ans
       print(" "*(n-2), end="" ) #***
       print("*",end="")         #* *
       print("")                 #***       