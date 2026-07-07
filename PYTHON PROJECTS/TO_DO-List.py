def add_task(task):
    f = open("todo.txt", "a")
    f.write(task + "\n")
    f.close()
    print("Task added!")

def view_tasks():
    f = open("todo.txt", "r")
    print("Your tasks:")
    for line in f:
        print("-", line.strip())
    f.close()

add_task("Learn Python file handling")
add_task("Practice 5 problems")
view_tasks()