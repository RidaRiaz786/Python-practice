import requests

try:
    response = requests.get("https://official-joke-api.appspot.com/random_joke")
    timeout=5  # Set a timeout for the request

    # Check if request was successful
    if response.status_code == 200:
        data = response.json()
        print("Joke:", data["setup"])
        print("Answer:", data["punchline"])
    else:
        print(f"Error: Status code {response.status_code}")

except requests.exceptions.ConnectionError:
    print("No internet connection!")
except requests.exceptions.Timeout:
    print("Request timed out!")
except requests.exceptions.RequestException as e:
    print(f"Something went wrong: {e}")