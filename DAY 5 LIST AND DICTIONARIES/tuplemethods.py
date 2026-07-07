a = ("rohan" , 32 , 41 , 41)
b = ("harry" , 35 , 67 ,54)
no = a.count(41) #gives new string not existing one 
print(a)
print(no)
i = a.index(41)
print(i)
concatenated = a + b
print(concatenated)
repeated = a * 3
print(repeated)
print(41 in a)  #gives true or false
print(len(a))
#print(min(b))  #does nOT work beacuse tuple contains string to do it tehre should be all intger for min and max
#print(max(a))
sliced = a[1:3]
print(sliced)
e , f , g , h = a  #unpacking
print(e , f , g , h)

