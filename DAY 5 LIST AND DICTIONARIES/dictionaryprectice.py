word = {
    "madad" : "help",
    "kursi" : "chair"
}
words = input("enter word you want meaning of: ")
print(word[words])

d = {}
for i in range(1,5):
    name = input("enter friends name: ") # if two keys are same than first will be updated with second one
    n = input("enter your favourite language: ") #if value are same than no error occurs it prints simply
    d.update({name : n})
print(d)