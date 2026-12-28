import requests

r = requests.post("http://127.0.0.1:8000/ask", json={"question": "Can I get a refund?"})
print(r.status_code, r.json())

r = requests.post("http://127.0.0.1:8000/ask", json={"wrong_field": "hello"})
print(r.status_code, r.json())

r = requests.get("http://127.0.0.1:8000/log")
print(r.status_code, r.json())