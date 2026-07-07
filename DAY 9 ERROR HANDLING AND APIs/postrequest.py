import requests

url = "https://jsonplaceholder.typicode.com/posts"

data = {
    "title": "My First Post",
    "body": "This is the content",
    "userId": 1
}

response = requests.post(url, json=data)
print(response.status_code)  # 201 = created
print(response.json())