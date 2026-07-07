'''f = open("myfile.txt")
content = f.read()
if("twinkle" in content):
    print("Twinkle is present in the file")
else:
    print("Twinkle is not present in the file")

f.close()'''

#2
"""import random
def game():
    print("you are playing the game")
    score = random.randint(1, 62)
    with open("myfile.txt") as f:
        highscore = f.read()
        if(highscore != ""):
            highscore = int(highscore)
        else:
            highscore = 0
    print(f"your score is {score}")
    if(score >= highscore):
        with open("myfile.txt", "w") as f:
            f.write(str(score))   #beacuse write takes string as input
    return score
game()"""

#3
'''def generatetable(n):
    table = ""
    for i in range(1, 11):
        table += f"{n} x {i} = {n*i}\n"
    with open("myfile.txt", "w") as f:
        f.write(table)
generatetable(5)'''

#4
'''with open("myfile.txt", "r") as f:
    content = f.read()
    content = content.replace("twinkle", "######")
    with open("myfile.txt", "w") as f:
        f.write(content)
'''
#5
'''words = ["twinkle", "how", "i", "bad"]
with open("myfile.txt", "r") as f:
    content = f.read()
    for word in words:
        content = content.replace(word, "######")
    with open("myfile.txt", "w") as f:
        f.write(content)'''

#6
''''with open("myfile.txt", "r") as f:
    content = f.read()
if "python" in content:
    print("python is present in the file")
else:
    print("python is not present in the file")'''

#7
'''with open("myfile.txt", "r") as f:
    lines = f.readlines()
lineno = 1
for line in lines:
    if "python" in line:
        print(f"python is present in the line:{lineno}")
        break
    lineno += 1
else:
        print("python is not present in the file")'''

#8
'''with open("myfile.txt", "r") as f:
    content = f.read()
with open("file2.txt", "w") as f:
    f.write(content)'''

#9
''''with open("myfile.txt", "r") as f:
    content1 = f.read()
with open("file2.txt", "r") as f:
    content2 = f.read()
if content1 == content2:
    print("Both files are same")
else:
    print("Both files are not same")'''''

#10
'''with(open("myfile.txt", "w") as f):
    f.write("")     '''      ##wipe out all content of the file

#11
import os
os.rename("myfile.txt", "newfile.txt")
