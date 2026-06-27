def max_num(num1, num2, num3):
    if num1 >= num2 and num1 >= num3:
        return num1
    elif num2 >= num1 and num2 >= num3:
        return num2
    else:
        return num3

print(max_num(3, 4, 5))

def can_vote(age):
    if age >=18:
        return True
    else:
        return False
print(can_vote(20))
print(can_vote(17))

def greet_user(name):
    return "Hello, " + name + "! Welcome back."
# Calling the function with a string
message = greet_user("Alice")
print(message)  
# Output: Hello, Alice! Welcome back.

def get_evens(numbers_list):
    evens = []
    for num in numbers_list:
        if num % 2 == 0:
            evens.append(num)
    return evens
# Calling the function with a list
my_numbers = [1, 2, 3, 4, 5, 6]
print(get_evens(my_numbers))  
# Output: [2, 4, 6]