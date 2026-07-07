try:
    num = int(input("Enter a number: "))
    print(f"You entered: {num}")
##except ValueError:
    #print("Invalid input. Please enter a valid integer.")
except Exception as e:
    print(f"An error occurred: {e}")

#2
try:
    f = open("non_existent_file.txt", "r")
    print(f.read())
except FileNotFoundError:
    print("File not found.")
except Exception as e:
    print(f"An error occurred: {e}")
finally:
    print("this always executed, whether an exception occurred or not.")