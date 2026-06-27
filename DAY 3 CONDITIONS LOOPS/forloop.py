for letter in "Python":
    print(letter)

fruits = ["Apple", "Peach", "Pear"]
print(len(fruits))
for fruit in fruits:
    print(fruit)
for name in fruits:
    print(name)
for index in range (10):
    print(index)
for index in range (3, 10):
    print(index)
for index in range (len(fruits)):
        print(fruits[index]) #fruits[0], fruits[1], fruits[2]
for index in range (5):
        if index == 0:
            print("First iteration")
        else:
            print("Not first")