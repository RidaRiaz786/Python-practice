import requests

def ask_claude(message):
    url = "https://api.anthropic.com/v1/messages"

    headers = {
        "x-api-key": "YOUR_API_KEY",
        "content-type": "application/json",
        "anthropic-version": "2023-06-01"
    }

    data = {
        "model": "claude-sonnet-4-6",
        "max_tokens": 500,
        "messages": [
            {"role": "user", "content": message}
        ]
    }

    response = requests.post(url, headers=headers, json=data)
    result = response.json()
    return result["content"][0]["text"] #we are not using the actual key here, so this is just a placeholder for the actual key. You should replace "YOUR_API_KEY" with your actual API key from Anthropic. The response structure may vary based on the API's actual response format, so you may need to adjust the way you access the text in the response.

reply = ask_claude("What is Python?")
print(reply)