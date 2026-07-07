s = set()
for i in range(1 ,7):
    n = int(input("enter a number: "))
    s.add(n)
print(s)
a = set()
a.add(18)
a.add("18")
a.add(18.0)
print(len(a))   #the length comes two because 18 == 18.0

c = {1 , 3 , 4 , [1,2]} #error because we cant add set and lists in set

