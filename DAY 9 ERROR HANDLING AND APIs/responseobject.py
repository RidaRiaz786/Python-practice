
import requests


response = requests.get("https://api.agify.io?name=ali")

print(response.status_code)   # 200 = success, 404 = not found, 500 = server error
print(response.text)          # raw response as string
print(response.json())        # response converted to Python dictionary
print(response.headers)       # information about the response
print(response.url)           # the URL that was called