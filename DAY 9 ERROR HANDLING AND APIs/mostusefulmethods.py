import requests

# GET request
'''response = requests.get(url)
response = requests.get(url, params={"key": "value"})
response = requests.get(url, headers={"Authorization": "key"})
response = requests.get(url, timeout=5)

# POST request
response = requests.post(url, json={"key": "value"})
response = requests.post(url, data={"key": "value"})

# Response methods
response.status_code    # check if successful
response.json()         # get JSON data as dictionary
response.text           # get raw text response
response.headers        # get response headers'''