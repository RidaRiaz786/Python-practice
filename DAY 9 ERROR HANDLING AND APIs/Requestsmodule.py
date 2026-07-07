import requests
r = requests.get('https://api.github.com/events')
print(r.status_code)
print(r.headers['content-type']) 
print(r.encoding)
print(r.text)
print(r.json())
with open("index.html", 'w') as f:
    f.write(str(r.json()))

