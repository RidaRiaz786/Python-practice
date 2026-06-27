name = input("enter your name ")
print(f"good morning {name}")   #f string is used to print name 

letter = '''dear <|Name|>,
        You are selected!
        <|Date|>'''
print(letter.replace("<|Name|>", name).replace("<|Date|>", "10/10/2020"))  #replace the name and date in the letter

intro = "My name is  Harry"
print(intro.find("  ")) #find the index of double space in string
print(intro.replace("  "," ")) #replace double space with single space in string