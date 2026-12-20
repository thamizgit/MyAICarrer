import requests

# GET request to an API
response = requests.get("https://api.github.com/users/octocat", timeout=10)

print(response.status_code)
print(type(response.text))

data = response.json() # shortcut for json.loads(response.text)
print(type(data))
print(data["name"])

# POST request to an API
api_key = "test-key-123"

headers = {
    "Authorization": f"Bearer {api_key}",
    "Content-Type": "application/json"
}

body = {
    "model": "some-model",
    "messages": [
        {"role": "user", "content": "Say hello in Tamil"}
    ]
}

response = requests.post(
    "https://httpbin.org/post",
    headers=headers,
    json=body, #takes your Python dictionary and turns it into JSON for you, like json.dumps
    timeout=10
)

echo = response.json()
print(response.status_code)
print(echo["json"]["messages"][0]["content"])
print(echo["headers"]["Authorization"])



## Reliable API solution - practice

def send_prompt(prompt):
    model_key = "key-123"
    auth_token = '4494229424920'
    body = {
        "model": f"gpt-{model_key}",
        "messages": [
            {"role": "user", "content": prompt}
        ]
    }
    headers = {
        "Authorization": f"Bearer {auth_token}",
        "Content-Type": "application/json"
    }
    try:
        response = requests.post(
            "https://httpbin.org/post",
            headers=headers,
            json=body, #takes your Python dictionary and turns it into JSON for you, like json.dumps
            timeout=10
        )
        response.raise_for_status() #raises an error for any HTTP error code
        return response.json()["json"]["messages"][0]["content"]
    except requests.exceptions.RequestException as e:
        print("Error:", e)
        return None
    except KeyError:
        print("Error: Expected key 'messages' not found in the response")
        return None

prompts = ["Summarize my emails", "Translate hello to Tamil", "Write a haiku about rain"]

for prompt in prompts:
    print(send_prompt(prompt))
