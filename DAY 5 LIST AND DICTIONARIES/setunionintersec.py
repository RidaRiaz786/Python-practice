s1 = {1 , 2 , 3 ,4 ,5 ,6 , "Harry"}
s2 = {2 , 4 , 3 , 6 , "Rohan"}

print(s1.union(s2))  #give both sets value
print(s1.intersection(s2)) # take the common values of both sets
print({1,2}.issubset(s1))
print(s1.issuperset({1,3,5}))