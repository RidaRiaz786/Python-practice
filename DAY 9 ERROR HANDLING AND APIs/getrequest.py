import requests

response = requests.get("https://official-joke-api.appspot.com/random_joke")

print(response)              # <Response [200]>
print(response.status_code)  # 200
print(response.text)         # raw text response
print(response.json())       # parsed as dictionary