#c = 5*(f-32)/9
f = int(input("enter temp in f: "))
def f_to_c(f):
    c = 5*(f-32)/9
    print(round(c,2))
   # return 5*(f-32)/9
#print(f"round{f_to_c(f)} C")
f_to_c(f)