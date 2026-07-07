marks = {
    "Harry": 100,
    "Rohan": 23,
    "Zain":56,
    "list":[1 , 3 ,5]
}
print(marks.items())
print(marks.keys())
print(marks.values())
print(marks.get("Harry")) #print(marks["Harry"]) both gives 100 but they are different if we write harry2 tuple one ives none while other returns error
marks.update({"Harry" : 99 , "Zain" : 58})
print(marks)
#print(marks.clear()) #delete all elements
a = marks.copy()
print(a)
b = marks.pop("Zain")
print(b)
c = marks.pop("Zain" , 22)
print(c)
print(marks)
d = marks.get("Harry" , 59)
print(d)
e =marks.popitem()
print(e)
print(marks)