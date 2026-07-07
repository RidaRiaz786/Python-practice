import requests

response = requests.get("https://official-joke-api.appspot.com/random_joke")
data = response.json()

# Access specific values
print(data["setup"])       # joke question
print(data["punchline"])   # joke answer
print(data["type"])        # joke category
print(data["id"])          # joke id