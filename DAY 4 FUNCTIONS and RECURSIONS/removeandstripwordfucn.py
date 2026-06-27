"""l = ["Harry" , "Rohan" , "Zain" , "Potter"]
def rem(l , word ):
    for item in l:
        return l.remove(word)
print(rem(1 , "an"))""" # tis will not work

l = ["Harry" , "Rohan" , "Zain" , "an"]
def rem(l, word):
    n = []
    for item in l:
        if not(item == word):
            n.append(item.strip(word))
    return n 
print(rem(l, "an")) 
