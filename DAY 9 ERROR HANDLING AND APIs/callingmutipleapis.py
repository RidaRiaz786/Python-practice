import requests

def get_joke():
    response = requests.get(
        "https://official-joke-api.appspot.com/random_joke",
        timeout=5
    )
    data = response.json()
    return data["setup"], data["punchline"]

def guess_age(name):
    response = requests.get(
        f"https://api.agify.io?name={name}",
        timeout=5
    )
    data = response.json()
    return data["age"]

# Use both functions
setup, punchline = get_joke()
print(f"Joke: {setup}")
print(f"Answer: {punchline}")

name = input("Enter your name: ")
age = guess_age(name)
print(f"Predicted age for {name}: {age}")